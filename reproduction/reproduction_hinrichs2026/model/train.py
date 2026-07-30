"""Smoke test + full training loop for mode_encoder v3.1.

Ablation-aware: 支持
  - 自定义 mode 权重与禁用 head
  - 自定义 val subjects
  - 自定义 output dir（不会覆盖 outputs_full）
  - 评估时同时输出 balanced accuracy / macro-F1 / 混淆矩阵
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from torch.utils.data import DataLoader, WeightedRandomSampler
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from model import ModeEncoder, CVTTrainingLoss, build_loss_weights, ALL_HEAD_NAMES, DEFAULT_LOSS_WEIGHTS
from dataset import ModeEncoderDataset, split_by_subject, split_stratified, balanced_sample_weights


# 全局 log file handle，每个 epoch 立即 flush
_LOG_FILE: Path | None = None


def log(msg: str) -> None:
    """同时 print 到 stdout 和写入 log file (立即 flush)."""
    print(msg, flush=True)
    if _LOG_FILE is not None:
        with _LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(msg + "\n")


# === 多分类指标（不依赖 sklearn，避免多装一个包） ===

def confusion_matrix_np(y_true: np.ndarray, y_pred: np.ndarray, num_classes: int) -> np.ndarray:
    """返回 shape=(num_classes, num_classes) 的混淆矩阵，行=真实，列=预测。"""
    cm = np.zeros((num_classes, num_classes), dtype=np.int64)
    for t, p in zip(y_true.tolist(), y_pred.tolist()):
        if 0 <= t < num_classes and 0 <= p < num_classes:
            cm[t, p] += 1
    return cm


def per_class_metrics(cm: np.ndarray) -> dict[str, dict[str, float]]:
    """从混淆矩阵计算每类的 precision/recall/f1/support。"""
    out: dict[str, dict[str, float]] = {}
    n = cm.shape[0]
    for c in range(n):
        tp = float(cm[c, c])
        fp = float(cm[:, c].sum() - tp)
        fn = float(cm[c, :].sum() - tp)
        support = float(cm[c, :].sum())
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
        out[str(c)] = {
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "support": support,
        }
    return out


def macro_f1_from_cm(cm: np.ndarray) -> float:
    metrics = per_class_metrics(cm)
    if not metrics:
        return 0.0
    return float(np.mean([m["f1"] for m in metrics.values()]))


def balanced_accuracy_from_cm(cm: np.ndarray) -> float:
    """balanced accuracy = mean per-class recall。"""
    metrics = per_class_metrics(cm)
    if not metrics:
        return 0.0
    return float(np.mean([m["recall"] for m in metrics.values()]))


def evaluate(model, val_loader, device, loss_fn, num_classes: int = 4):
    """Eval on val set; return (avg_loss, mode_acc, balanced_acc, macro_f1, cm, mode_true, mode_pred)。"""
    model.eval()
    total_loss = 0.0
    n_batches = 0
    all_true: list[int] = []
    all_pred: list[int] = []
    with torch.no_grad():
        for batch in val_loader:
            wav = batch["wav"].to(device)
            targets = {k: v.to(device) for k, v in batch["targets"].items()}
            outs = model(wav)
            loss, _ = loss_fn(outs, targets)
            total_loss += loss.item()
            n_batches += 1
            preds = outs["mode_logits"].argmax(dim=-1)
            all_true.extend(targets["mode_id"].cpu().numpy().tolist())
            all_pred.extend(preds.cpu().numpy().tolist())
    model.train()
    avg_loss = total_loss / max(n_batches, 1)
    y_true = np.asarray(all_true, dtype=np.int64)
    y_pred = np.asarray(all_pred, dtype=np.int64)
    cm = confusion_matrix_np(y_true, y_pred, num_classes)
    mode_acc = float((y_true == y_pred).mean()) if len(y_true) else 0.0
    bal_acc = balanced_accuracy_from_cm(cm)
    mf1 = macro_f1_from_cm(cm)
    return avg_loss, mode_acc, bal_acc, mf1, cm, y_true, y_pred


def parse_disabled_heads(s: str) -> list[str]:
    """解析 --disabled-heads 输入，逗号或空格分隔。空字符串返回空列表。"""
    if not s:
        return []
    parts = [p.strip() for p in s.replace(",", " ").split() if p.strip()]
    unknown = [p for p in parts if p not in ALL_HEAD_NAMES]
    if unknown:
        raise ValueError(f"Unknown head(s): {unknown}. Allowed: {ALL_HEAD_NAMES}")
    return parts


def load_resume_state(model, resume_dir: Path, output_dir: Path):
    """从已有 output_dir 加载模型权重与最佳指标。

    Returns:
        (resume_from_epoch, best_val_mode_acc, best_val_balanced_acc,
         best_val_macro_f1, best_val_loss, best_epoch)
    """
    best_pt = resume_dir / "best.pt"
    history_path = resume_dir / "history.json"

    if not best_pt.exists():
        raise FileNotFoundError(f"--resume-from: best.pt not found at {best_pt}")

    ckpt = torch.load(best_pt, map_location="cpu", weights_only=False)
    model.load_state_dict(ckpt["model_state_dict"])
    log(f"[RESUME] loaded model weights from {best_pt}")
    log(f"[RESUME]   resumed epoch={ckpt.get('epoch')}, val_mode_acc={ckpt.get('val_mode_acc'):.3f}, "
        f"bal_acc={ckpt.get('val_balanced_acc'):.3f}, macro_f1={ckpt.get('val_macro_f1'):.3f}")

    # 从 history.json 读取已完成的 epoch 数（比 best.pt 里的 epoch 更可靠）
    n_done = 0
    best_val_mode_acc = ckpt.get("val_mode_acc", 0.0)
    best_val_balanced_acc = ckpt.get("val_balanced_acc", 0.0)
    best_val_macro_f1 = ckpt.get("val_macro_f1", 0.0)
    best_val_loss = ckpt.get("val_loss", float("inf"))
    best_epoch = ckpt.get("epoch", 0)

    if history_path.exists():
        try:
            history = json.loads(history_path.read_text(encoding="utf-8"))
            n_done = max((h.get("epoch", 0) for h in history), default=0)
            log(f"[RESUME] history.json shows {n_done} epoch(s) already completed")
            # 找出历史中真正的最优（防止 best.pt 是中间态）
            best_in_hist = max(
                history,
                key=lambda h: h.get("val_mode_acc", -1.0),
                default=None,
            )
            if best_in_hist is not None:
                best_val_mode_acc = best_in_hist.get("val_mode_acc", best_val_mode_acc)
                best_val_balanced_acc = best_in_hist.get("val_balanced_acc", best_val_balanced_acc)
                best_val_macro_f1 = best_in_hist.get("val_macro_f1", best_val_macro_f1)
                best_val_loss = best_in_hist.get("val_loss", best_val_loss)
                best_epoch = best_in_hist.get("epoch", best_epoch)
                log(f"[RESUME] best from history: epoch={best_epoch}, val_mode_acc={best_val_mode_acc:.3f}")
        except Exception as e:  # noqa: BLE001
            log(f"[RESUME] WARN: failed to parse history.json: {e}")

    log(f"[RESUME] will resume from epoch={n_done + 1}")
    return n_done, best_val_mode_acc, best_val_balanced_acc, best_val_macro_f1, best_val_loss, best_epoch


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--features", type=Path, required=True)
    parser.add_argument(
        "--output-dir", type=Path, required=True,
        help="训练产物（best.pt / history.json / train.log）输出目录。",
    )
    parser.add_argument("--epochs", type=int, default=20)
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--lr", type=float, default=3e-5)
    parser.add_argument("--num-workers", type=int, default=2)
    parser.add_argument("--limit", type=int, default=None,
                        help="只训练前 N 个样本 (smoke test 用)")
    parser.add_argument("--val-subjects", nargs="+", default=["s4"],
                        help="旧切分: 整个 subject 划为 val. 仅在 --split-strategy=subject 时生效.")
    parser.add_argument("--split-strategy", choices=["subject", "stratified"], default="subject",
                        help="subject=旧切分(整个 singer 当 val); stratified=按 (subject,source,mode) 每组留 "
                             "--val-frac 给 val, 让 val 覆盖全部 mic×singer.")
    parser.add_argument("--val-frac", type=float, default=0.10,
                        help="--split-strategy=stratified 时每个 group 划给 val 的比例.")
    parser.add_argument("--balanced-sampler", action="store_true",
                        help="用 WeightedRandomSampler 让每个 batch 中 4 个 mode 比例接近 1:1:1:1.")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--mode-weight", type=float, default=0.35,
                        help="mode 头在总损失中的权重；剩余 head 按默认比例分配到 (1-mode_weight)。")
    parser.add_argument("--disabled-heads", type=str, default="",
                        help="逗号或空格分隔的 head 名列表，权重置 0。例如 'singer'。")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--resume-from", type=Path, default=None,
        help="从已有 output-dir 续训：会读取其 best.pt (model weights) 与 history.json (已完成的 epoch)，"
             "跳过这些 epoch 继续。注意：optimizer/scheduler 状态不会被恢复，仅恢复模型权重与最佳指标。",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    # 安全保护：如果不是续训，则拒绝静默覆盖 best.pt
    if args.resume_from is None and (args.output_dir / "best.pt").exists():
        raise FileExistsError(
            f"Refusing to overwrite existing best.pt at {args.output_dir/'best.pt'}. "
            "Use a fresh --output-dir, or pass --resume-from to continue."
        )

    torch.manual_seed(args.seed)
    np.random.seed(args.seed)

    disabled = parse_disabled_heads(args.disabled_heads)
    loss_weights = build_loss_weights(
        mode_weight=args.mode_weight,
        disabled_heads=disabled,
    )

    # 初始化 log file（续训时 append，非续训时清空）
    global _LOG_FILE
    _LOG_FILE = args.output_dir / "train.log"
    if args.resume_from is None:
        _LOG_FILE.write_text("", encoding="utf-8")  # 清空

    log(f"=== mode_encoder v3.1 training ===")
    log(f"features: {args.features}")
    log(f"output_dir: {args.output_dir}")
    log(f"epochs={args.epochs} batch={args.batch_size} lr={args.lr}")
    log(f"val_subjects={args.val_subjects}")
    log(f"mode_weight={args.mode_weight} disabled_heads={disabled}")
    log(f"resolved_loss_weights={loss_weights}")
    log(f"sum(weights)={sum(loss_weights.values()):.6f}")
    log(f"seed={args.seed}")

    # 把权重 + 元信息写进 config.json，便于 aggregate.py 读取
    config_path = args.output_dir / "config.json"
    config_path.write_text(
        json.dumps(
            {
                "features": str(args.features),
                "epochs": args.epochs,
                "batch_size": args.batch_size,
                "lr": args.lr,
                "num_workers": args.num_workers,
                "val_subjects": args.val_subjects,
                "split_strategy": args.split_strategy,
                "val_frac": args.val_frac,
                "balanced_sampler": args.balanced_sampler,
                "mode_weight": args.mode_weight,
                "disabled_heads": disabled,
                "loss_weights": loss_weights,
                "default_loss_weights": DEFAULT_LOSS_WEIGHTS,
                "seed": args.seed,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    # === Load data ===
    df = pd.read_parquet(args.features)
    if args.limit:
        df = df.head(args.limit)
    print(f"total samples: {len(df)}")

    # === Split strategy ===
    if args.split_strategy == "stratified":
        df_train, df_val = split_stratified(
            df, val_frac=args.val_frac, seed=args.seed,
        )
        log(f"split strategy: stratified (val_frac={args.val_frac}, seed={args.seed})")
    else:
        df_train, df_val = split_by_subject(df, args.val_subjects)
        log(f"split strategy: subject (val_subjects={args.val_subjects})")

    print(f"train: {len(df_train)}  val: {len(df_val)}")
    print(f"train modes: {df_train['annotated_mode'].value_counts().to_dict()}")
    print(f"val modes:   {df_val['annotated_mode'].value_counts().to_dict()}")
    print(f"train subjects: {df_train['subject'].value_counts().to_dict()}")
    print(f"val subjects:   {df_val['subject'].value_counts().to_dict()}")
    print(f"train sources:  {df_train['source'].value_counts().to_dict()}")
    print(f"val sources:    {df_val['source'].value_counts().to_dict()}")

    train_ds = ModeEncoderDataset(df_train)
    val_ds = ModeEncoderDataset(df_val)

    # === Balanced sampler (可选) ===
    if args.balanced_sampler:
        mode_ids = train_ds.mode_ids  # dataset 已预解析
        sample_weights = balanced_sample_weights(mode_ids, num_classes=4)
        sampler = WeightedRandomSampler(
            weights=sample_weights,
            num_samples=len(train_ds),
            replacement=True,  # 少数类需要重复采才能接近均匀
        )
        train_loader = DataLoader(
            train_ds, batch_size=args.batch_size, sampler=sampler,
            num_workers=args.num_workers, pin_memory=True,
        )
        # 打印一下各类采样权重便于诊断
        from dataset import compute_class_weights
        cw = compute_class_weights(mode_ids, num_classes=4)
        log(f"balanced sampler ON, class_weights={cw.round(3).tolist()}, replacement=True")
    else:
        train_loader = DataLoader(
            train_ds, batch_size=args.batch_size, shuffle=True,
            num_workers=args.num_workers, pin_memory=True,
        )

    val_loader = DataLoader(
        val_ds, batch_size=args.batch_size, shuffle=False,
        num_workers=args.num_workers, pin_memory=True,
    )

    # === Model ===
    device = torch.device(args.device if torch.cuda.is_available() else "cpu")
    log(f"device: {device}")
    model = ModeEncoder().to(device)
    loss_fn = CVTTrainingLoss(loss_weights=loss_weights).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
        optimizer, T_max=args.epochs * len(train_loader), eta_min=args.lr * 0.01
    )

    # === Train loop ===
    best_val_mode_acc = 0.0
    best_val_balanced_acc = 0.0
    best_val_macro_f1 = 0.0
    best_val_loss = float("inf")
    best_epoch = -1
    overall_t0 = time.time()
    epoch_history: list[dict] = []

    # === Resume ===
    resume_from_epoch = 0
    if args.resume_from is not None:
        resume_from_epoch, best_val_mode_acc, best_val_balanced_acc, best_val_macro_f1, best_val_loss, best_epoch = load_resume_state(
            model, args.resume_from, args.output_dir
        )
        if (args.output_dir / "history.json").exists():
            try:
                epoch_history = json.loads((args.output_dir / "history.json").read_text(encoding="utf-8"))
            except Exception:  # noqa: BLE001
                epoch_history = []

    for epoch in range(resume_from_epoch, args.epochs):
        model.train()
        t0 = time.time()
        running_loss = 0.0
        n_batches = 0
        running_mode_correct = 0
        running_mode_total = 0

        pbar = tqdm(train_loader, desc=f"epoch {epoch+1}/{args.epochs}", file=sys.stdout)
        for batch in pbar:
            wav = batch["wav"].to(device)
            targets = {k: v.to(device) for k, v in batch["targets"].items()}

            outs = model(wav)
            loss, losses = loss_fn(outs, targets)

            optimizer.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
            optimizer.step()
            scheduler.step()

            running_loss += loss.item()
            n_batches += 1
            preds = outs["mode_logits"].argmax(dim=-1)
            running_mode_correct += (preds == targets["mode_id"]).sum().item()
            running_mode_total += targets["mode_id"].numel()

            pbar.set_postfix(loss=f"{loss.item():.4f}", mode_acc=f"{running_mode_correct/running_mode_total:.3f}")

        train_loss = running_loss / max(n_batches, 1)
        train_mode_acc = running_mode_correct / max(running_mode_total, 1)

        # Eval
        val_loss, val_mode_acc, val_bal_acc, val_mf1, val_cm, _, _ = evaluate(
            model, val_loader, device, loss_fn, num_classes=4
        )
        elapsed = time.time() - t0
        total_elapsed = time.time() - overall_t0

        # ETA 估算
        avg_epoch_time = total_elapsed / (epoch + 1)
        eta_sec = avg_epoch_time * (args.epochs - epoch - 1)

        log_line = (f"epoch {epoch+1}/{args.epochs} "
                    f"train_loss={train_loss:.4f} train_mode_acc={train_mode_acc:.3f} "
                    f"val_loss={val_loss:.4f} val_mode_acc={val_mode_acc:.3f} "
                    f"val_bal_acc={val_bal_acc:.3f} val_macro_f1={val_mf1:.3f} "
                    f"epoch_time={elapsed:.0f}s "
                    f"total={total_elapsed/60:.1f}min "
                    f"ETA={eta_sec/60:.0f}min")
        log(log_line)
        epoch_history.append({
            "epoch": epoch + 1,
            "train_loss": train_loss,
            "train_mode_acc": train_mode_acc,
            "val_loss": val_loss,
            "val_mode_acc": val_mode_acc,
            "val_balanced_acc": val_bal_acc,
            "val_macro_f1": val_mf1,
            "val_confusion_matrix": val_cm.tolist(),
            "epoch_time_sec": elapsed,
        })

        # Save best (按 val_mode_acc 选最优；balanced/f1 仅记录不参与选 best)
        if val_mode_acc > best_val_mode_acc:
            best_val_mode_acc = val_mode_acc
            best_val_balanced_acc = val_bal_acc
            best_val_macro_f1 = val_mf1
            best_val_loss = val_loss
            best_epoch = epoch + 1
            ckpt = {
                "epoch": epoch + 1,
                "model_state_dict": model.state_dict(),
                "val_loss": val_loss,
                "val_mode_acc": val_mode_acc,
                "val_balanced_acc": val_bal_acc,
                "val_macro_f1": val_mf1,
                "loss_weights": loss_weights,
                "config": {
                    "mode_weight": args.mode_weight,
                    "disabled_heads": disabled,
                    "val_subjects": args.val_subjects,
                    "seed": args.seed,
                },
            }
            ckpt_path = args.output_dir / "best.pt"
            torch.save(ckpt, ckpt_path)
            log(f"  >>> saved best: {ckpt_path} (mode_acc={val_mode_acc:.3f}, bal_acc={val_bal_acc:.3f}, macro_f1={val_mf1:.3f})")

        # 写 history JSON (方便后续分析)
        history_path = args.output_dir / "history.json"
        history_path.write_text(json.dumps(epoch_history, indent=2), encoding="utf-8")

    # === Final summary ===
    summary = {
        "output_dir": str(args.output_dir),
        "best_epoch": best_epoch,
        "best_val_loss": best_val_loss,
        "best_val_mode_acc": best_val_mode_acc,
        "best_val_balanced_acc": best_val_balanced_acc,
        "best_val_macro_f1": best_val_macro_f1,
        "mode_weight": args.mode_weight,
        "disabled_heads": disabled,
        "val_subjects": args.val_subjects,
        "seed": args.seed,
        "total_time_min": (time.time() - overall_t0) / 60.0,
        "n_train": int(len(df_train)),
        "n_val": int(len(df_val)),
    }
    (args.output_dir / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    log(f"\n=== Training done ===")
    log(f"best epoch: {best_epoch}")
    log(f"best val_mode_acc: {best_val_mode_acc:.3f}")
    log(f"best val_balanced_acc: {best_val_balanced_acc:.3f}")
    log(f"best val_macro_f1: {best_val_macro_f1:.3f}")
    log(f"best val_loss: {best_val_loss:.4f}")
    log(f"total time: {(time.time() - overall_t0)/60:.1f}min")
    log(f"log: {_LOG_FILE}")


if __name__ == "__main__":
    main()
