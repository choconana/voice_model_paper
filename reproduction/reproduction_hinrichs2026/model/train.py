"""Smoke test + full training loop for mode_encoder v3.1."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from torch.utils.data import DataLoader
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from model import ModeEncoder, CVTTrainingLoss
from dataset import ModeEncoderDataset, split_by_subject


# 全局 log file handle，每个 epoch 立即 flush
_LOG_FILE: Path | None = None


def log(msg: str) -> None:
    """同时 print 到 stdout 和写入 log file (立即 flush)."""
    print(msg, flush=True)
    if _LOG_FILE is not None:
        with _LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(msg + "\n")


def evaluate(model, val_loader, device, loss_fn):
    """Eval on val set; return (avg_loss, mode_acc)."""
    model.eval()
    total_loss = 0.0
    correct_mode = 0
    total_mode = 0
    n_batches = 0
    with torch.no_grad():
        for batch in val_loader:
            wav = batch["wav"].to(device)
            targets = {k: v.to(device) for k, v in batch["targets"].items()}
            outs = model(wav)
            loss, _ = loss_fn(outs, targets)
            total_loss += loss.item()
            n_batches += 1
            preds = outs["mode_logits"].argmax(dim=-1)
            correct_mode += (preds == targets["mode_id"]).sum().item()
            total_mode += targets["mode_id"].numel()
    model.train()
    return total_loss / max(n_batches, 1), correct_mode / max(total_mode, 1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--features", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--epochs", type=int, default=20)
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--lr", type=float, default=3e-5)
    parser.add_argument("--num-workers", type=int, default=2)
    parser.add_argument("--limit", type=int, default=None,
                        help="只训练前 N 个样本 (smoke test 用)")
    parser.add_argument("--val-subjects", nargs="+", default=["s4"])
    parser.add_argument("--device", default="cuda")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    # 初始化 log file (epoch 级立即 flush)
    global _LOG_FILE
    _LOG_FILE = args.output_dir / "train.log"
    _LOG_FILE.write_text("", encoding="utf-8")  # 清空

    log(f"=== mode_encoder v3.1 training ===")
    log(f"features: {args.features}")
    log(f"output_dir: {args.output_dir}")
    log(f"epochs={args.epochs} batch={args.batch_size} lr={args.lr}")
    log(f"val_subjects={args.val_subjects}")

    # === Load data ===
    df = pd.read_parquet(args.features)
    if args.limit:
        df = df.head(args.limit)
    print(f"total samples: {len(df)}")
    df_train, df_val = split_by_subject(df, args.val_subjects)
    print(f"train: {len(df_train)}  val: {len(df_val)}")
    print(f"train modes: {df_train['annotated_mode'].value_counts().to_dict()}")
    print(f"val modes:   {df_val['annotated_mode'].value_counts().to_dict()}")

    train_ds = ModeEncoderDataset(df_train)
    val_ds = ModeEncoderDataset(df_val)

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
    loss_fn = CVTTrainingLoss().to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
        optimizer, T_max=args.epochs * len(train_loader), eta_min=args.lr * 0.01
    )

    # === Train loop ===
    best_val_loss = float("inf")
    best_mode_acc = 0.0
    overall_t0 = time.time()
    epoch_history = []

    for epoch in range(args.epochs):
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
        val_loss, val_mode_acc = evaluate(model, val_loader, device, loss_fn)
        elapsed = time.time() - t0
        total_elapsed = time.time() - overall_t0

        # ETA 估算
        avg_epoch_time = total_elapsed / (epoch + 1)
        eta_sec = avg_epoch_time * (args.epochs - epoch - 1)

        log_line = (f"epoch {epoch+1}/{args.epochs} "
                    f"train_loss={train_loss:.4f} train_mode_acc={train_mode_acc:.3f} "
                    f"val_loss={val_loss:.4f} val_mode_acc={val_mode_acc:.3f} "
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
            "epoch_time_sec": elapsed,
        })

        # Save best
        if val_mode_acc > best_mode_acc:
            best_mode_acc = val_mode_acc
            best_val_loss = val_loss
            ckpt = {
                "epoch": epoch + 1,
                "model_state_dict": model.state_dict(),
                "val_loss": val_loss,
                "val_mode_acc": val_mode_acc,
            }
            ckpt_path = args.output_dir / "best.pt"
            torch.save(ckpt, ckpt_path)
            log(f"  >>> saved best: {ckpt_path} (mode_acc={val_mode_acc:.3f})")

        # 写 history JSON (方便后续分析)
        history_path = args.output_dir / "history.json"
        history_path.write_text(json.dumps(epoch_history, indent=2), encoding="utf-8")

    # === Final log ===
    log(f"\n=== Training done ===")
    log(f"best mode_acc: {best_mode_acc:.3f}")
    log(f"best val_loss: {best_val_loss:.4f}")
    log(f"total time: {(time.time() - overall_t0)/60:.1f}min")
    log(f"log: {_LOG_FILE}")


if __name__ == "__main__":
    main()