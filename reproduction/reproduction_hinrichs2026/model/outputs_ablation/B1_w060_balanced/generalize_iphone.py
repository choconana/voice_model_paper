"""B1 best.pt 泛化能力测试: 在 IPhone 外部数据上推理.

数据来源: D:\\projects\\codes\\voice_models\\Retrieval-based-Voice-Conversion-WebUI\\data\\IPhone\\{Curbing,Edge,Neutral,Overdrive}\\*.wav
每个 wav 截/补到 6s window, model 推理 mode_logits, argmax 与子目录名对比.

输出:
  - iphone_generalization_summary.json  (acc / balanced_acc / macro_f1 / per-class metrics / confusion matrix)
  - iphone_predictions.csv              (每条 wav 的 path / true / pred / 4 个 prob)
  - iphone_generalization_report.md     (人类可读的报告)
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import librosa
import numpy as np
import pandas as pd
import torch

# 让 model / dataset 能 import
# 脚本在 ...model/outputs_ablation/B1_w060_balanced/, parents[3] = reproduction_hinrichs2026
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "model"))

from model import ModeEncoder  # noqa: E402


MODE_NAMES = ["Neutral", "Curbing", "Overdrive", "Edge"]
MODE2ID = {n: i for i, n in enumerate(MODE_NAMES)}
ID2MODE = {i: n for i, n in enumerate(MODE_NAMES)}


def load_model(checkpoint_path: Path, device: str = "cuda") -> ModeEncoder:
    ckpt = torch.load(checkpoint_path, map_location="cpu", weights_only=False)
    model = ModeEncoder()
    model.load_state_dict(ckpt["model_state_dict"])
    model.eval()
    if device == "cuda" and torch.cuda.is_available():
        model = model.cuda()
    return model


def confusion_matrix_np(y_true, y_pred, num_classes=4):
    cm = np.zeros((num_classes, num_classes), dtype=np.int64)
    for t, p in zip(y_true.tolist(), y_pred.tolist()):
        if 0 <= t < num_classes and 0 <= p < num_classes:
            cm[t, p] += 1
    return cm


def per_class_metrics(cm):
    out = {}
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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--checkpoint", type=Path,
        default=ROOT / "model" / "outputs_ablation" / "B1_w060_balanced" / "best.pt",
    )
    parser.add_argument(
        "--data-root", type=Path,
        default=Path(r"D:\projects\codes\voice_models\Retrieval-based-Voice-Conversion-WebUI\data\IPhone"),
    )
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--sr", type=int, default=16000)
    parser.add_argument("--max-seconds", type=float, default=6.0)
    parser.add_argument("--limit-per-class", type=int, default=None,
                        help="每类最多推理几个 wav (smoke test 用)")
    args = parser.parse_args()

    if args.output_dir is None:
        args.output_dir = args.checkpoint.parent
    args.output_dir.mkdir(parents=True, exist_ok=True)

    # 1) 收集所有 wav
    all_wavs = []
    for mode_name in MODE_NAMES:
        sub = args.data_root / mode_name
        if not sub.exists():
            print(f"[WARN] missing dir: {sub}")
            continue
        wavs = sorted(sub.glob("*.wav"))
        if args.limit_per_class is not None:
            wavs = wavs[: args.limit_per_class]
        for w in wavs:
            all_wavs.append((w, mode_name))
    print(f"[gen] total wavs: {len(all_wavs)}")
    by_mode = {m: sum(1 for _, m2 in all_wavs if m2 == m) for m in MODE_NAMES}
    print(f"[gen] by mode: {by_mode}")

    # 2) 加载模型
    print(f"[gen] loading: {args.checkpoint}")
    model = load_model(args.checkpoint, args.device)
    ckpt_meta = torch.load(args.checkpoint, map_location="cpu", weights_only=False)
    print(f"[gen] ckpt: epoch={ckpt_meta.get('epoch')}, val_mode_acc={ckpt_meta.get('val_mode_acc'):.3f}, "
          f"val_bal={ckpt_meta.get('val_balanced_acc'):.3f}")

    # 3) 推理
    max_samples = int(args.max_seconds * args.sr)
    rows = []
    t0 = time.time()

    for i, (wav_path, true_mode) in enumerate(all_wavs):
        try:
            y, _ = librosa.load(str(wav_path), sr=args.sr, mono=True)
        except Exception as e:
            print(f"[WARN] failed to load {wav_path}: {e}")
            continue
        if len(y) > max_samples:
            y = y[:max_samples]
        elif len(y) < max_samples:
            y = np.pad(y, (0, max_samples - len(y)))

        wav_t = torch.from_numpy(y.astype(np.float32)).unsqueeze(0)
        if args.device == "cuda" and torch.cuda.is_available():
            wav_t = wav_t.cuda()

        with torch.no_grad():
            outs = model(wav_t)

        mode_logits = outs["mode_logits"][0].cpu().numpy()
        mode_id = int(np.argmax(mode_logits))
        mode_probs = np.exp(mode_logits) / np.exp(mode_logits).sum()

        rows.append({
            "path": str(wav_path),
            "filename": wav_path.name,
            "true_mode": true_mode,
            "true_id": MODE2ID[true_mode],
            "pred_mode": ID2MODE[mode_id],
            "pred_id": mode_id,
            "p_neutral": float(mode_probs[0]),
            "p_curbing": float(mode_probs[1]),
            "p_overdrive": float(mode_probs[2]),
            "p_edge": float(mode_probs[3]),
            "duration_sec": len(y) / args.sr,
            "correct": int(mode_id == MODE2ID[true_mode]),
        })

        if (i + 1) % 200 == 0 or (i + 1) == len(all_wavs):
            elapsed = time.time() - t0
            eta = elapsed / (i + 1) * (len(all_wavs) - i - 1)
            print(f"[gen] {i+1}/{len(all_wavs)} "
                  f"({(i+1)/len(all_wavs)*100:.1f}%) "
                  f"elapsed={elapsed:.1f}s ETA={eta:.1f}s")

    elapsed = time.time() - t0
    print(f"[gen] inference done in {elapsed:.1f}s ({elapsed/len(all_wavs)*1000:.1f}ms/wav)")

    # 4) 保存 CSV
    df = pd.DataFrame(rows)
    csv_path = args.output_dir / "iphone_predictions.csv"
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"[gen] csv: {csv_path}")

    # 5) 计算指标
    y_true = df["true_id"].values.astype(np.int64)
    y_pred = df["pred_id"].values.astype(np.int64)
    cm = confusion_matrix_np(y_true, y_pred, num_classes=4)
    acc = float((y_true == y_pred).mean())
    pcm = per_class_metrics(cm)
    bal_acc = float(np.mean([m["recall"] for m in pcm.values()]))
    macro_f1 = float(np.mean([m["f1"] for m in pcm.values()]))

    summary = {
        "checkpoint": str(args.checkpoint),
        "checkpoint_meta": {
            "epoch": ckpt_meta.get("epoch"),
            "val_mode_acc": ckpt_meta.get("val_mode_acc"),
            "val_balanced_acc": ckpt_meta.get("val_balanced_acc"),
            "val_macro_f1": ckpt_meta.get("val_macro_f1"),
            "val_loss": ckpt_meta.get("val_loss"),
        },
        "data_root": str(args.data_root),
        "n_total": int(len(df)),
        "n_by_mode": by_mode,
        "n_correct": int(df["correct"].sum()),
        "accuracy": acc,
        "balanced_accuracy": bal_acc,
        "macro_f1": macro_f1,
        "confusion_matrix": cm.tolist(),
        "per_class_metrics": {ID2MODE[int(k)]: v for k, v in pcm.items()},
        "inference_time_sec": elapsed,
        "ms_per_wav": elapsed / len(df) * 1000 if len(df) else 0.0,
        "params": {
            "sr": args.sr,
            "max_seconds": args.max_seconds,
            "limit_per_class": args.limit_per_class,
        },
    }
    summary_path = args.output_dir / "iphone_generalization_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[gen] summary: {summary_path}")

    # 6) 人类可读报告
    lines = [
        "# B1 best.pt 泛化能力测试报告",
        "",
        f"**Checkpoint**: `{args.checkpoint.name}`  ",
        f"**训练时指标**: val_acc={ckpt_meta.get('val_mode_acc'):.3f}, "
        f"val_bal={ckpt_meta.get('val_balanced_acc'):.3f}, "
        f"val_f1={ckpt_meta.get('val_macro_f1'):.3f}",
        "",
        f"**外部测试集**: `{args.data_root}`  ",
        f"**总样本数**: {len(df)}  ",
        f"**类别分布**: {by_mode}",
        "",
        "## 整体指标",
        "",
        f"- **Accuracy**: {acc*100:.2f}%",
        f"- **Balanced Accuracy**: {bal_acc*100:.2f}%",
        f"- **Macro-F1**: {macro_f1*100:.2f}%",
        "",
        "## Per-class metrics",
        "",
        "| mode | precision | recall | f1 | support |",
        "|---|---|---|---|---|",
    ]
    for m in MODE_NAMES:
        pm = pcm[str(MODE2ID[m])]
        lines.append(
            f"| {m} | {pm['precision']*100:.2f}% | {pm['recall']*100:.2f}% | "
            f"{pm['f1']*100:.2f}% | {int(pm['support'])} |"
        )

    lines.extend([
        "",
        "## 混淆矩阵 (行=真实, 列=预测)",
        "",
        "```text",
        "              " + "  ".join(f"{m:>9s}" for m in MODE_NAMES),
    ])
    for i, m in enumerate(MODE_NAMES):
        lines.append(f"  {m:12s}" + "  ".join(f"{int(cm[i, j]):>9d}" for j in range(4)))
    lines.append("```")
    lines.append("")
    lines.append(f"## 推理耗时")
    lines.append("")
    lines.append(f"- 总耗时: {elapsed:.1f}s")
    lines.append(f"- 单条: {elapsed/len(df)*1000:.1f}ms/wav")
    lines.append(f"- GPU: {'cuda' if args.device == 'cuda' and torch.cuda.is_available() else 'cpu'}")

    md_path = args.output_dir / "iphone_generalization_report.md"
    md_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[gen] report: {md_path}")
    print("\n=== Summary ===")
    print(f"Accuracy={acc*100:.2f}%  BalancedAcc={bal_acc*100:.2f}%  MacroF1={macro_f1*100:.2f}%")


if __name__ == "__main__":
    main()