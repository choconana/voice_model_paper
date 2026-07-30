"""歌曲推理: 在 B1 best.pt 上跑 6s 滑窗, 输出 4-mode 时序概率分布图.

Pipeline:
  1. librosa.load(sr=16000, mono=True) → 单声道 16kHz
  2. silence trim 头尾静音 (top_db=30)
  3. 滑窗 (默认 win=6s, hop=1s) → 喂 model
  4. 每个窗口: softmax(mode_logits) → 4 prob
  5. 输出: timeline.csv / timeline.json / 概率分布图 timeline.png
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import librosa
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch

# 中文字体 (避免图标题中文变方块)
plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False  # 让负号正常显示

# 让 model 能 import
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "model"))

from model import ModeEncoder  # noqa: E402


MODE_NAMES = ["Neutral", "Curbing", "Overdrive", "Edge"]
MODE_COLORS = {
    "Neutral":   "#9bb7d4",   # 灰蓝
    "Curbing":   "#f4a259",   # 橙
    "Overdrive": "#d96c75",   # 红
    "Edge":      "#7b5ea7",   # 紫
}


def load_model(checkpoint_path: Path, device: str = "cuda") -> ModeEncoder:
    ckpt = torch.load(checkpoint_path, map_location="cpu", weights_only=False)
    model = ModeEncoder()
    model.load_state_dict(ckpt["model_state_dict"])
    model.eval()
    if device == "cuda" and torch.cuda.is_available():
        model = model.cuda()
    return model, ckpt


def infer_window(model: ModeEncoder, wav: np.ndarray, device: str = "cuda") -> np.ndarray:
    """返回 4 个 mode 的 softmax prob."""
    wav_t = torch.from_numpy(wav.astype(np.float32)).unsqueeze(0)
    if device == "cuda" and torch.cuda.is_available():
        wav_t = wav_t.cuda()
    with torch.no_grad():
        outs = model(wav_t)
    logits = outs["mode_logits"][0].cpu().numpy()
    # softmax
    logits = logits - logits.max()  # 数值稳定
    p = np.exp(logits)
    p = p / p.sum()
    return p


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--audio", type=Path,
        default=Path(r"D:\projects\codes\voice_models\data\original_songs\vocals\李佳薇+-+煎熬+(live)_vocals.wav"),
    )
    parser.add_argument(
        "--checkpoint", type=Path,
        default=ROOT / "model" / "outputs_ablation" / "B1_w060_balanced" / "best.pt",
    )
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--sr", type=int, default=16000)
    parser.add_argument("--win-sec", type=float, default=6.0,
                        help="滑窗长度 (秒, 跟训练一致)")
    parser.add_argument("--hop-sec", type=float, default=1.0,
                        help="滑窗 hop (秒, 默认 1s 让曲线平滑)")
    parser.add_argument("--trim-silence", action="store_true", default=True,
                        help="是否 trim 头尾静音")
    parser.add_argument("--top-db", type=float, default=30.0,
                        help="librosa.effects.split 的 top_db")
    parser.add_argument("--title", type=str, default=None,
                        help="图标题 (默认从文件名推断)")
    args = parser.parse_args()

    if args.output_dir is None:
        args.output_dir = args.checkpoint.parent / "song_inference"
    args.output_dir.mkdir(parents=True, exist_ok=True)

    print(f"[song] loading: {args.audio}")
    y, sr = librosa.load(str(args.audio), sr=args.sr, mono=True)
    duration_orig = len(y) / sr
    print(f"[song] duration (raw): {duration_orig:.1f}s = {duration_orig/60:.2f}min")

    # Trim 头尾静音 (可选)
    if args.trim_silence:
        y_trim, _ = librosa.effects.trim(y, top_db=args.top_db)
        duration_trim = len(y_trim) / sr
        print(f"[song] duration (after trim top_db={args.top_db}): {duration_trim:.1f}s "
              f"(removed {duration_orig - duration_trim:.1f}s)")
        y = y_trim

    duration = len(y) / sr

    # 加载模型
    print(f"[song] loading model: {args.checkpoint}")
    model, ckpt = load_model(args.checkpoint, args.device)
    print(f"[song] ckpt: epoch={ckpt.get('epoch')}, val_acc={ckpt.get('val_mode_acc'):.3f}, "
          f"val_bal={ckpt.get('val_balanced_acc'):.3f}")

    # 滑窗
    win = int(args.win_sec * sr)
    hop = int(args.hop_sec * sr)
    if hop < 1:
        hop = 1
    n_windows = max(1, (len(y) - win) // hop + 1)
    print(f"[song] win={args.win_sec}s, hop={args.hop_sec}s, total windows={n_windows}")

    times_center = []
    probs_all = []

    t0 = time.time()
    for i in range(n_windows):
        start = i * hop
        end = min(start + win, len(y))
        seg = y[start:end]
        # pad 到 win (如果尾窗 < 6s, 跟训练时一致)
        if len(seg) < win:
            seg = np.pad(seg, (0, win - len(seg)))

        p = infer_window(model, seg, args.device)
        time_center = (start + end) / 2 / sr
        times_center.append(time_center)
        probs_all.append(p.tolist())

        if (i + 1) % 50 == 0 or (i + 1) == n_windows:
            elapsed = time.time() - t0
            eta = elapsed / (i + 1) * (n_windows - i - 1)
            print(f"[song] {i+1}/{n_windows} elapsed={elapsed:.1f}s ETA={eta:.1f}s")

    elapsed = time.time() - t0
    print(f"[song] inference done in {elapsed:.1f}s "
          f"({elapsed/n_windows*1000:.1f}ms/window)")

    # 构造 dataframe
    times_center = np.array(times_center)
    probs_all = np.array(probs_all)  # (n_windows, 4)
    dominant_idx = probs_all.argmax(axis=1)
    dominant_mode = [MODE_NAMES[i] for i in dominant_idx]

    df = pd.DataFrame({
        "time_sec": times_center,
        "p_neutral": probs_all[:, 0],
        "p_curbing": probs_all[:, 1],
        "p_overdrive": probs_all[:, 2],
        "p_edge": probs_all[:, 3],
        "dominant_mode": dominant_mode,
        "dominant_prob": probs_all.max(axis=1),
    })
    csv_path = args.output_dir / "timeline.csv"
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"[song] csv: {csv_path}")

    # JSON 摘要
    summary = {
        "audio": str(args.audio),
        "checkpoint": str(args.checkpoint),
        "checkpoint_meta": {
            "epoch": ckpt.get("epoch"),
            "val_mode_acc": ckpt.get("val_mode_acc"),
            "val_balanced_acc": ckpt.get("val_balanced_acc"),
            "val_macro_f1": ckpt.get("val_macro_f1"),
        },
        "duration_sec": duration,
        "duration_orig_sec": duration_orig,
        "n_windows": int(n_windows),
        "win_sec": args.win_sec,
        "hop_sec": args.hop_sec,
        "trim_silence": args.trim_silence,
        "inference_time_sec": elapsed,
        "ms_per_window": elapsed / n_windows * 1000,
        "mode_distribution": {m: int(np.sum(np.array(dominant_mode) == m)) for m in MODE_NAMES},
        "mode_distribution_pct": {
            m: float(np.sum(np.array(dominant_mode) == m)) / n_windows * 100 for m in MODE_NAMES
        },
    }
    json_path = args.output_dir / "timeline_summary.json"
    json_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[song] json: {json_path}")

    # === 画图 ===
    title = args.title or f"{args.audio.stem} (live vocals, B1 best.pt)"

    # === 10s 聚合: 每 10s 求 4 mode 概率平均 (作为"该 10s 内总概率") ===
    bin_size = 10.0
    bins = np.arange(0, duration + bin_size, bin_size)
    bin_centers = (bins[:-1] + bins[1:]) / 2
    bin_probs = np.zeros((len(bin_centers), 4))
    for i, center in enumerate(bin_centers):
        mask = (df["time_sec"] >= bins[i]) & (df["time_sec"] < bins[i + 1])
        if mask.sum() > 0:
            bin_probs[i] = df.loc[mask, [f"p_{m.lower()}" for m in MODE_NAMES]].mean().values
    bin_df = pd.DataFrame({
        "bin_start_sec": bins[:-1],
        "bin_end_sec": bins[1:],
        "bin_center_sec": bin_centers,
    })
    for j, m in enumerate(MODE_NAMES):
        bin_df[f"avg_p_{m.lower()}"] = bin_probs[:, j]
    bin_csv_path = args.output_dir / "timeline_bins10s.csv"
    bin_df.to_csv(bin_csv_path, index=False, encoding="utf-8-sig")
    print(f"[song] bin10s csv: {bin_csv_path}")

    fig, axes = plt.subplots(3, 1, figsize=(16, 10), sharex=True,
                             gridspec_kw={"height_ratios": [3, 1, 3]})

    # 上: 4 mode 概率曲线
    ax = axes[0]
    for m in MODE_NAMES:
        col = f"p_{m.lower()}"
        ax.plot(df["time_sec"], df[col], label=m, color=MODE_COLORS[m], linewidth=1.6)
    ax.set_ylim(0, 1)
    ax.set_ylabel("Mode Probability")
    ax.set_title(f"{title}\n"
                 f"(val_acc={ckpt.get('val_mode_acc'):.3f}, val_bal={ckpt.get('val_balanced_acc'):.3f})",
                 fontsize=12)
    ax.legend(loc="upper right", ncol=4, framealpha=0.85)
    ax.grid(True, alpha=0.3)

    # 下: dominant mode (填色条)
    ax2 = axes[1]
    mode_id = np.array([MODE_NAMES.index(m) for m in dominant_mode])
    # 用阶梯函数画出 dominant mode
    for m in MODE_NAMES:
        mask = (np.array(dominant_mode) == m)
        ax2.fill_between(df["time_sec"], 0, 1, where=mask,
                          color=MODE_COLORS[m], alpha=0.7, label=m)
    ax2.set_ylim(0, 1)
    ax2.set_yticks([])
    ax2.set_xlabel("Time (seconds)")
    ax2.set_ylabel("Dominant Mode")
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="upper right", ncol=4, framealpha=0.85)

    # x 轴用分钟
    def sec2min(x, _):
        return f"{x/60:.1f}"
    from matplotlib.ticker import FuncFormatter
    ax2.xaxis.set_major_formatter(FuncFormatter(sec2min))

    # 下: 10s 聚合堆叠 (从下到上: Neutral/Curbing/Overdrive/Edge)
    ax3 = axes[2]
    # 堆叠基线从 0 开始累加
    bottom = np.zeros(len(bin_centers))
    # 按 MODE_NAMES 顺序: Neutral -> Curbing -> Overdrive -> Edge
    for m in MODE_NAMES:
        avg_col = f"avg_p_{m.lower()}"
        ax3.fill_between(bin_df["bin_center_sec"], bottom, bottom + bin_df[avg_col],
                          color=MODE_COLORS[m], alpha=0.85, label=m,
                          step="mid")
        bottom = bottom + bin_df[avg_col].values
    # 画一条 1.0 的水平参考线 (理论最大堆叠高度)
    ax3.axhline(1.0, color="gray", linestyle="--", linewidth=0.8, alpha=0.6)
    ax3.set_ylim(0, max(1.05, float(bottom.max() * 1.05)))
    ax3.set_ylabel("10s 聚合 mode 概率 (堆叠)")
    ax3.set_xlabel("时间 (分:秒)")
    ax3.grid(True, alpha=0.3)
    # 在每个 bin 中心标出 4 mode 数值 (小字)
    for i, c in enumerate(bin_centers):
        if i % 3 == 0:  # 每 3 个 bin 标一次避免拥挤
            text = "\n".join(
                f"{m}={bin_df.iloc[i][f'avg_p_{m.lower()}']:.2f}"
                for m in MODE_NAMES
            )
            ax3.annotate(text, xy=(c, bottom[i]),
                         xytext=(0, -2), textcoords="offset points",
                         ha="center", va="top", fontsize=6, color="black", alpha=0.6)
    ax3.legend(loc="upper right", ncol=4, framealpha=0.85)
    ax3.xaxis.set_major_formatter(FuncFormatter(sec2min))

    plt.tight_layout()
    png_path = args.output_dir / "timeline.png"
    plt.savefig(png_path, dpi=140, bbox_inches="tight")
    plt.close()
    print(f"[song] png: {png_path}")

    # === 终端摘要 ===
    print("\n" + "=" * 60)
    print(f"歌曲时长: {duration:.1f}s ({duration/60:.2f}min)")
    print(f"窗口数: {n_windows} (win={args.win_sec}s, hop={args.hop_sec}s)")
    print(f"推理耗时: {elapsed:.1f}s ({elapsed/n_windows*1000:.1f}ms/window)")
    print("\nDominant mode 分布:")
    dominant_arr = np.array(dominant_mode)
    for m in MODE_NAMES:
        cnt = int((dominant_arr == m).sum())
        pct = cnt / n_windows * 100
        bar = "█" * int(pct / 2)
        print(f"  {m:12s} {cnt:4d} windows  {pct:5.1f}%  {bar}")
    print("=" * 60)


if __name__ == "__main__":
    main()