"""Visualize mode_encoder inference results on a long audio.

Reads timeline.csv + summary.json from infer_long.py output dir,
draws a 5-row dashboard:
  Row 1: Mode timeline (categorical)
  Row 2: Mode probability heatmap
  Row 3: Pitch (Hz)
  Row 4: Loudness (dB)
  Row 5: HNR + alpha_ratio (spectral features)
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


MODE_COLORS = {
    "Neutral": "#7FBCFF",     # 浅蓝
    "Curbing": "#FFD966",     # 黄
    "Overdrive": "#FF9966",   # 橙
    "Edge": "#FF6666",        # 红
}
MODE_NAMES = ["Neutral", "Curbing", "Overdrive", "Edge"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--results-dir", type=Path, required=True,
                        help="infer_long.py 的输出目录")
    parser.add_argument("--output", type=Path, default=None,
                        help="输出图片路径 (默认 results-dir/timeline.png)")
    args = parser.parse_args()

    csv_path = args.results_dir / "timeline.csv"
    summary_path = args.results_dir / "summary.json"
    if not csv_path.exists():
        raise FileNotFoundError(f"timeline.csv not found: {csv_path}")

    df = pd.read_csv(csv_path)
    summary = json.loads(summary_path.read_text(encoding="utf-8")) if summary_path.exists() else None
    t = df["time_sec"].values

    # 5 行 dashboard
    fig, axes = plt.subplots(5, 1, figsize=(16, 11), sharex=True,
                              gridspec_kw={"height_ratios": [1.2, 2.0, 1.5, 1.5, 1.5]})

    # === Row 1: Mode timeline (categorical band) ===
    ax = axes[0]
    mode_ids = df["mode_id"].values
    # 用色块铺成时间线
    for i in range(len(df) - 1):
        mode_name = MODE_NAMES[mode_ids[i]]
        ax.axvspan(t[i], t[i + 1], facecolor=MODE_COLORS[mode_name], alpha=0.85)
    # legend
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor=MODE_COLORS[m], alpha=0.85, label=m)
               for m in MODE_NAMES]
    ax.legend(handles=handles, loc="upper right", ncol=4, fontsize=10)
    ax.set_ylabel("Mode", fontsize=11)
    ax.set_yticks([])
    ax.set_title(f"Mode Encoder v3.1 inference — {df.shape[0]} windows, "
                 f"{df['time_sec'].max():.0f}s total", fontsize=13, pad=10)

    # === Row 2: Mode probability heatmap ===
    ax = axes[1]
    probs = df[["p_neutral", "p_curbing", "p_overdrive", "p_edge"]].values.T  # (4, T)
    im = ax.imshow(probs, aspect="auto", cmap="viridis",
                   extent=[t[0], t[-1], 4, 0], interpolation="nearest", vmin=0, vmax=1)
    ax.set_yticks([3.5, 2.5, 1.5, 0.5])
    ax.set_yticklabels(MODE_NAMES, fontsize=10)
    ax.set_ylabel("Mode\nprobability", fontsize=11)
    cbar = plt.colorbar(im, ax=ax, fraction=0.025, pad=0.01)
    cbar.set_label("p", fontsize=9)

    # === Row 3: Pitch (Hz) ===
    ax = axes[2]
    ax.plot(t, df["pitch_hz"], color="#1f77b4", linewidth=1.5)
    ax.fill_between(t, df["pitch_hz"], alpha=0.2, color="#1f77b4")
    ax.set_ylabel("Pitch (Hz)", fontsize=11)
    if summary is not None:
        ax.axhline(summary["pitch_mean_hz"], color="gray", linestyle="--",
                   linewidth=1, alpha=0.7, label=f"mean {summary['pitch_mean_hz']:.0f} Hz")
        ax.legend(loc="upper right", fontsize=9)
    ax.grid(True, alpha=0.3)

    # === Row 4: Loudness (dB) ===
    ax = axes[3]
    ax.plot(t, df["loudness_db"], color="#2ca02c", linewidth=1.5)
    ax.fill_between(t, df["loudness_db"], alpha=0.2, color="#2ca02c")
    ax.set_ylabel("Loudness (dB)", fontsize=11)
    if summary is not None:
        ax.axhline(summary["loudness_mean_db"], color="gray", linestyle="--",
                   linewidth=1, alpha=0.7, label=f"mean {summary['loudness_mean_db']:.1f} dB")
        ax.legend(loc="upper right", fontsize=9)
    ax.grid(True, alpha=0.3)

    # === Row 5: HNR + alpha ===
    ax = axes[4]
    ax.plot(t, df["hnr"], color="#9467bd", linewidth=1.5, label="HNR (dB)")
    ax.plot(t, df["alpha_ratio"], color="#ff7f0e", linewidth=1.5, label="α-ratio (dB)")
    ax.set_ylabel("Spectral (dB)", fontsize=11)
    ax.set_xlabel("Time (s)", fontsize=11)
    ax.legend(loc="upper right", fontsize=9)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    out = args.output or (args.results_dir / "timeline.png")
    plt.savefig(out, dpi=120, bbox_inches="tight")
    print(f"saved: {out}")

    # === 额外：mode 段落标注 ===
    # 把连续相同 mode 合并成段
    segments = []
    cur_mode = df["mode_name"].iloc[0]
    seg_start = df["time_sec"].iloc[0]
    for i in range(1, len(df)):
        if df["mode_name"].iloc[i] != cur_mode:
            segments.append({"mode": cur_mode,
                             "start_sec": float(seg_start),
                             "end_sec": float(df["time_sec"].iloc[i]),
                             "duration_sec": float(df["time_sec"].iloc[i] - seg_start)})
            cur_mode = df["mode_name"].iloc[i]
            seg_start = df["time_sec"].iloc[i]
    segments.append({"mode": cur_mode,
                     "start_sec": float(seg_start),
                     "end_sec": float(df["time_sec"].iloc[-1]),
                     "duration_sec": float(df["time_sec"].iloc[-1] - seg_start)})
    seg_df = pd.DataFrame(segments)
    seg_path = args.results_dir / "mode_segments.csv"
    seg_df.to_csv(seg_path, index=False)
    print(f"segments: {seg_path}")
    print(f"  total segments: {len(seg_df)}")
    # 打印长段（>5s）
    long_segs = seg_df[seg_df["duration_sec"] > 5].sort_values("duration_sec", ascending=False)
    print(f"  long segments (>5s): {len(long_segs)}")
    for _, row in long_segs.head(15).iterrows():
        print(f"    {row['mode']:10s} {row['start_sec']:6.1f}s - {row['end_sec']:6.1f}s "
              f"({row['duration_sec']:5.1f}s)")


if __name__ == "__main__":
    main()