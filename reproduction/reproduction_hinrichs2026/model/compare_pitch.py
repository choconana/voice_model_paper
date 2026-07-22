"""Compare model-predicted pitch vs algorithmic pitch (librosa.pyin + parselmouth).

Input: a long audio file (already has inference results in timeline.csv)
Output:
  - per-window: algorithmic pitch + model pitch + error
  - aggregate: Pearson correlation, MAE, RMSE
  - scatter plot
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import librosa
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import parselmouth
from parselmouth.praat import call


def algorithmic_pitch_pyin(y: np.ndarray, sr: int) -> float:
    """librosa.pyin: probabilistic YIN. Median of voiced frames."""
    try:
        f0, voiced_flag, _ = librosa.pyin(
            y, fmin=librosa.note_to_hz("C2"),
            fmax=librosa.note_to_hz("C6"), sr=sr,
        )
        voiced = f0[voiced_flag & ~np.isnan(f0)]
        return float(np.median(voiced)) if len(voiced) > 0 else 0.0
    except Exception:
        return 0.0


def algorithmic_pitch_parselmouth(y: np.ndarray, sr: int) -> float:
    """Praat autocorrelation pitch. Median of voiced frames."""
    try:
        snd = parselmouth.Sound(y, sampling_frequency=sr)
        pitch = call(snd, "To Pitch", 0.01, 75.0, 500.0)
        f0_vals = pitch.selected_array["frequency"]
        voiced = f0_vals[f0_vals > 0]
        return float(np.median(voiced)) if len(voiced) > 0 else 0.0
    except Exception:
        return 0.0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--audio", type=Path, required=True)
    parser.add_argument("--timeline", type=Path, required=True,
                        help="infer_long.py 输出的 timeline.csv")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--window-sec", type=float, default=5.0)
    parser.add_argument("--hop-sec", type=float, default=2.0)
    parser.add_argument("--method", choices=["pyin", "praat", "both"], default="both")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    print(f"loading: {args.audio}")
    y, sr = librosa.load(args.audio, sr=16000, mono=True)
    print(f"duration: {len(y)/sr:.1f}s")

    df = pd.read_csv(args.timeline)
    print(f"timeline rows: {len(df)}")

    win = int(args.window_sec * sr)
    hop = int(args.hop_sec * sr)

    pyin_list, praat_list = [], []
    print(f"computing algorithmic pitch ({args.method}) ...")
    for i, row in df.iterrows():
        start = int(row["start"] * sr)
        end = int(row["end"] * sr)
        seg = y[start:end]
        if args.method in ("pyin", "both"):
            pyin_list.append(algorithmic_pitch_pyin(seg, sr))
        if args.method in ("praat", "both"):
            praat_list.append(algorithmic_pitch_parselmouth(seg, sr))

    if "pyin" in args.method or "both" in args.method:
        df["pitch_pyin"] = pyin_list
    if "praat" in args.method or "both" in args.method:
        df["pitch_praat"] = praat_list

    # === 误差 ===
    df["err_pyin"] = df["pitch_hz"] - df["pitch_pyin"]
    df["err_praat"] = df["pitch_hz"] - df["pitch_praat"]

    # === 统计 ===
    stats = {}
    if "pyin" in args.method or "both" in args.method:
        valid_pyin = df[df["pitch_pyin"] > 0]
        if len(valid_pyin) > 5:
            corr = valid_pyin["pitch_hz"].corr(valid_pyin["pitch_pyin"], method="pearson")
            mae = (valid_pyin["err_pyin"].abs()).mean()
            rmse = np.sqrt((valid_pyin["err_pyin"] ** 2).mean())
            bias = valid_pyin["err_pyin"].mean()
            stats["pyin"] = {
                "n_valid": int(len(valid_pyin)),
                "pearson_r": float(corr),
                "mae_hz": float(mae),
                "rmse_hz": float(rmse),
                "bias_hz": float(bias),
            }
            print(f"\n=== librosa.pyin vs model ===")
            print(f"  valid windows: {len(valid_pyin)} / {len(df)}")
            print(f"  Pearson r:     {corr:.3f}")
            print(f"  MAE:           {mae:.2f} Hz")
            print(f"  RMSE:          {rmse:.2f} Hz")
            print(f"  bias:          {bias:+.2f} Hz")

    if "praat" in args.method or "both" in args.method:
        valid_praat = df[df["pitch_praat"] > 0]
        if len(valid_praat) > 5:
            corr = valid_praat["pitch_hz"].corr(valid_praat["pitch_praat"], method="pearson")
            mae = (valid_praat["err_praat"].abs()).mean()
            rmse = np.sqrt((valid_praat["err_praat"] ** 2).mean())
            bias = valid_praat["err_praat"].mean()
            stats["praat"] = {
                "n_valid": int(len(valid_praat)),
                "pearson_r": float(corr),
                "mae_hz": float(mae),
                "rmse_hz": float(rmse),
                "bias_hz": float(bias),
            }
            print(f"\n=== parselmouth (Praat) vs model ===")
            print(f"  valid windows: {len(valid_praat)} / {len(df)}")
            print(f"  Pearson r:     {corr:.3f}")
            print(f"  MAE:           {mae:.2f} Hz")
            print(f"  RMSE:          {rmse:.2f} Hz")
            print(f"  bias:          {bias:+.2f} Hz")

    # === Save outputs ===
    csv_out = args.output_dir / "pitch_comparison.csv"
    df.to_csv(csv_out, index=False)
    print(f"\ncsv: {csv_out}")
    stats_out = args.output_dir / "pitch_comparison.json"
    stats_out.write_text(json.dumps(stats, indent=2), encoding="utf-8")
    print(f"json: {stats_out}")

    # === Plot ===
    fig, axes = plt.subplots(3, 1, figsize=(16, 10), sharex=True)

    # Row 1: 三条曲线
    ax = axes[0]
    ax.plot(df["time_sec"], df["pitch_hz"], label="model", color="#1f77b4", linewidth=1.5)
    if "pyin" in args.method or "both" in args.method:
        ax.plot(df["time_sec"], df["pitch_pyin"], label="librosa.pyin", color="#ff7f0e",
                linewidth=1.2, alpha=0.8)
    if "praat" in args.method or "both" in args.method:
        ax.plot(df["time_sec"], df["pitch_praat"], label="parselmouth (Praat)", color="#2ca02c",
                linewidth=1.2, alpha=0.8)
    ax.set_ylabel("Pitch (Hz)", fontsize=11)
    ax.set_title("Model vs Algorithmic pitch", fontsize=13)
    ax.legend(loc="upper right")
    ax.grid(True, alpha=0.3)

    # Row 2: 误差
    ax = axes[1]
    if "pyin" in args.method or "both" in args.method:
        ax.plot(df["time_sec"], df["err_pyin"], label="model − pyin", color="#ff7f0e",
                linewidth=1.0, alpha=0.8)
    if "praat" in args.method or "both" in args.method:
        ax.plot(df["time_sec"], df["err_praat"], label="model − praat", color="#2ca02c",
                linewidth=1.0, alpha=0.8)
    ax.axhline(0, color="black", linewidth=0.8, alpha=0.5)
    ax.set_ylabel("Error (Hz)", fontsize=11)
    ax.legend(loc="upper right")
    ax.grid(True, alpha=0.3)

    # Row 3: scatter
    ax = axes[2]
    if "pyin" in stats:
        ax.scatter(df["pitch_pyin"], df["pitch_hz"], alpha=0.5, s=20, color="#ff7f0e",
                   label=f"pyin r={stats['pyin']['pearson_r']:.3f}")
    if "praat" in stats:
        ax.scatter(df["pitch_praat"], df["pitch_hz"], alpha=0.5, s=20, color="#2ca02c",
                   label=f"praat r={stats['praat']['pearson_r']:.3f}")
    lo = min(df["pitch_hz"].min(), df["pitch_pyin"].min() if "pyin" in df else 1e9,
             df["pitch_praat"].min() if "praat" in df else 1e9)
    hi = max(df["pitch_hz"].max(), df["pitch_pyin"].max() if "pyin" in df else 0,
             df["pitch_praat"].max() if "praat" in df else 0)
    ax.plot([lo, hi], [lo, hi], color="black", linestyle="--", alpha=0.5, label="y=x")
    ax.set_xlabel("Algorithmic pitch (Hz)", fontsize=11)
    ax.set_ylabel("Model pitch (Hz)", fontsize=11)
    ax.legend(loc="upper left")
    ax.grid(True, alpha=0.3)
    ax.set_aspect("equal", adjustable="datalim")

    plt.tight_layout()
    out_png = args.output_dir / "pitch_comparison.png"
    plt.savefig(out_png, dpi=120, bbox_inches="tight")
    print(f"png: {out_png}")


if __name__ == "__main__":
    main()