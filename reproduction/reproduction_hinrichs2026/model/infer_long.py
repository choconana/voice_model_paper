"""Long audio inference: load best.pt, slide window, output mode timeline + 14-dim controls."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import librosa
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from model import ModeEncoder
from dataset import REGRESSION_NORM


# === 标签常量 ===
MODE_NAMES = ["Neutral", "Curbing", "Overdrive", "Edge"]
VOWEL_NAMES = ["a", "e", "i", "o", "u"]
MIC_NAMES = ["behringer", "messmikrofon", "motorolaone", "iphone"]
SINGER_NAMES = ["s1", "s2", "s3", "s4"]


def load_model(checkpoint_path: Path, device: str = "cuda") -> tuple[ModeEncoder, dict]:
    ckpt = torch.load(checkpoint_path, map_location="cpu", weights_only=False)
    model = ModeEncoder()
    model.load_state_dict(ckpt["model_state_dict"])
    model.eval()
    if device == "cuda" and torch.cuda.is_available():
        model = model.cuda()
    return model, ckpt


def denorm(name: str, z: float) -> float:
    """z-score 归一化逆操作."""
    mu, sigma = REGRESSION_NORM[name]
    return z * sigma + mu


def infer_window(model: ModeEncoder, wav: np.ndarray, sr: int = 16000, device: str = "cuda") -> dict:
    """对单个 window (max 6s) 跑 mode_encoder."""
    if len(wav) > 6 * sr:
        wav = wav[: 6 * sr]
    elif len(wav) < sr:  # <1s 太短，用零填充
        wav = np.pad(wav, (0, sr - len(wav)))
    wav_t = torch.from_numpy(wav.astype(np.float32)).unsqueeze(0)
    if device == "cuda" and torch.cuda.is_available():
        wav_t = wav_t.cuda()
    with torch.no_grad():
        outs = model(wav_t)

    # 解析
    mode_logits = outs["mode_logits"][0].cpu().numpy()
    mode_id = int(np.argmax(mode_logits))
    mode_probs = (np.exp(mode_logits) / np.exp(mode_logits).sum()).tolist()

    return {
        "mode_id": mode_id,
        "mode_name": MODE_NAMES[mode_id],
        "mode_probs": mode_probs,
        "pitch_hz": denorm("pitch_hz", float(outs["pitch_pred"][0].cpu())),
        "loudness_db": denorm("loudness_db", float(outs["loudness_pred"][0].cpu())),
        "duration_s": denorm("duration_s", float(outs["duration_pred"][0].cpu())),
        "hnr": denorm("hnr", float(outs["hnr_pred"][0].cpu())),
        "spectral_tilt": denorm("spectral_tilt", float(outs["spectral_tilt_pred"][0].cpu())),
        "alpha_ratio": denorm("alpha_ratio", float(outs["alpha_pred"][0].cpu())),
        "formant_ratio": denorm("formant_ratio", float(outs["formant_ratio_pred"][0].cpu())),
        "lt_high": [
            denorm("lt_high", float(x))
            for x in outs["lt_high_pred"][0].cpu().numpy()
        ],
        "vowel_id": int(torch.argmax(outs["vowel_logits"][0]).cpu()),
        "vowel_name": VOWEL_NAMES[int(torch.argmax(outs["vowel_logits"][0]).cpu())],
        "mic_id": int(torch.argmax(outs["mic_logits"][0]).cpu()),
        "singer_id": int(torch.argmax(outs["singer_logits"][0]).cpu()),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--audio", type=Path, required=True)
    parser.add_argument("--checkpoint", type=Path,
                        default=Path(__file__).parent / "outputs_full/best.pt")
    parser.add_argument("--window-sec", type=float, default=5.0,
                        help="滑窗长度 (秒)")
    parser.add_argument("--hop-sec", type=float, default=2.0,
                        help="hop length (秒, <window_sec 会有 overlap)")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--device", default="cuda")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    print(f"loading: {args.audio}")
    y, sr = librosa.load(args.audio, sr=16000, mono=True)
    duration_total = len(y) / sr
    print(f"duration: {duration_total:.1f}s ({duration_total/60:.1f} min)")

    print(f"loading model: {args.checkpoint}")
    model, ckpt = load_model(args.checkpoint, args.device)
    print(f"checkpoint: epoch={ckpt['epoch']}, val_mode_acc={ckpt['val_mode_acc']:.3f}")

    # 滑窗
    win = int(args.window_sec * sr)
    hop = int(args.hop_sec * sr)
    if hop < 1:
        hop = 1

    results = []
    t0 = time.time()
    n_windows = max(1, (len(y) - win) // hop + 1)
    print(f"windows: {n_windows}, hop={args.hop_sec}s, win={args.window_sec}s")

    import tqdm
    for i in tqdm.tqdm(range(n_windows)):
        start = i * hop
        end = min(start + win, len(y))
        seg = y[start:end]

        out = infer_window(model, seg, sr, args.device)
        out["start_sec"] = start / sr
        out["end_sec"] = end / sr
        out["time_center_sec"] = (start + end) / 2 / sr
        results.append(out)

    elapsed = time.time() - t0
    print(f"inference: {elapsed:.1f}s ({elapsed/n_windows*1000:.0f}ms/window)")

    # === 输出 1: JSON 完整 ===
    json_path = args.output_dir / "inference_full.json"
    json_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"json: {json_path}")

    # === 输出 2: CSV 时间线 ===
    rows = []
    for r in results:
        rows.append({
            "time_sec": r["time_center_sec"],
            "start": r["start_sec"],
            "end": r["end_sec"],
            "mode_id": r["mode_id"],
            "mode_name": r["mode_name"],
            "p_neutral": r["mode_probs"][0],
            "p_curbing": r["mode_probs"][1],
            "p_overdrive": r["mode_probs"][2],
            "p_edge": r["mode_probs"][3],
            "pitch_hz": r["pitch_hz"],
            "loudness_db": r["loudness_db"],
            "hnr": r["hnr"],
            "alpha_ratio": r["alpha_ratio"],
            "spectral_tilt": r["spectral_tilt"],
        })
    df = pd.DataFrame(rows)
    csv_path = args.output_dir / "timeline.csv"
    df.to_csv(csv_path, index=False)
    print(f"csv: {csv_path}")

    # === 输出 3: 摘要统计 ===
    mode_counts = df["mode_name"].value_counts().to_dict()
    mode_durations = {k: v * args.hop_sec for k, v in mode_counts.items()}

    summary = {
        "audio": str(args.audio),
        "duration_total_sec": duration_total,
        "n_windows": n_windows,
        "window_sec": args.window_sec,
        "hop_sec": args.hop_sec,
        "inference_time_sec": elapsed,
        "ms_per_window": elapsed / n_windows * 1000,
        "checkpoint": str(args.checkpoint),
        "val_mode_acc_trained": ckpt["val_mode_acc"],
        "mode_distribution": mode_counts,
        "mode_duration_sec": mode_durations,
        "mode_duration_pct": {k: v * args.hop_sec / duration_total * 100
                              for k, v in mode_counts.items()},
        "pitch_range_hz": [float(df["pitch_hz"].min()), float(df["pitch_hz"].max())],
        "pitch_mean_hz": float(df["pitch_hz"].mean()),
        "loudness_range_db": [float(df["loudness_db"].min()), float(df["loudness_db"].max())],
        "loudness_mean_db": float(df["loudness_db"].mean()),
        "hnr_mean_db": float(df["hnr"].mean()),
        "alpha_mean_db": float(df["alpha_ratio"].mean()),
    }
    summary_path = args.output_dir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"summary: {summary_path}")

    # === 打印摘要 ===
    print(f"\n{'='*60}")
    print(f"Mode 分布 (总时长 {duration_total:.0f}s):")
    for mode, count in mode_counts.items():
        sec = count * args.hop_sec
        pct = sec / duration_total * 100
        print(f"  {mode:12s} {count:4d} windows  {sec:6.0f}s  {pct:5.1f}%")
    print(f"\nPitch: {df['pitch_hz'].min():.1f} - {df['pitch_hz'].max():.1f} Hz (mean {df['pitch_hz'].mean():.1f})")
    print(f"Loudness: {df['loudness_db'].min():.1f} - {df['loudness_db'].max():.1f} dB (mean {df['loudness_db'].mean():.1f})")
    print(f"HNR: {df['hnr'].mean():.1f} dB  Alpha: {df['alpha_ratio'].mean():.1f} dB")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()