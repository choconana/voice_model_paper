"""
v3.1 features 验证脚本
=======================

读 features_hinrichs_v3_1.parquet，做 4 个层级的验证：
  1. 数据完整性：行数、列数、缺失值
  2. 算法 ground truth 覆盖率（每个 head 的有效率）
  3. 物理一致性：跨 head 的相关性检查
     - pitch 与 vowel 的关系（不同 vowel 应该有不同 pitch）
     - α-ratio 与 LTAS 高频的关系（α-ratio 高 ⟹ LTAS 高频高）
     - HNR 与 spectral_tilt 的关系（pressed HNR 高 + tilt 小）
  4. mode 区分度：每个 head 在 4 mode 上的分布
     - 计算 Kruskal-Wallis H 检验（>1 的 p < 0.05 表示区分度显著）

输出：validation_report.md
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kruskal


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--features",
        type=Path,
        required=True,
        help="features_hinrichs_v3_1.parquet 路径",
    )
    parser.add_argument(
        "--report",
        type=Path,
        required=True,
        help="输出 validation_report.md 路径",
    )
    args = parser.parse_args()

    df = pd.read_parquet(args.features)
    print(f"loaded: {args.features} ({len(df)} rows × {len(df.columns)} cols)")

    lines: list[str] = []
    lines.append("# v3.1 Features 验证报告")
    lines.append("")
    lines.append(f"数据规模: {len(df)} WAV × {len(df.columns)} 列")
    lines.append("")

    # === 1. 数据完整性 ===
    lines.append("## 1. 数据完整性")
    lines.append("")
    n = len(df)
    cols_to_check = [
        "pitch_hz", "loudness_db", "duration_s", "hnr", "spectral_tilt",
        "lt_2500", "lt_3500", "lt_5000", "lt_8000",
        "alpha_ratio", "singer_formant",
        "wsn_0", "wsn_10", "wsn_30", "wsn_63",
        "mps_0", "mps_15", "mps_31",
        "sffcc_0", "sffcc_6", "sffcc_12",
        "vowel_ipa", "mic_id", "singer_id",
    ]
    lines.append("| 字段 | 覆盖率 | 非零率 |")
    lines.append("|---|---|---|")
    for col in cols_to_check:
        if col not in df.columns:
            lines.append(f"| {col} | ❌ 列不存在 | - |")
            continue
        not_null = df[col].notna().sum()
        if df[col].dtype == object:
            not_zero = (df[col].astype(str).str.len() > 0).sum()
        else:
            not_zero = ((df[col] != 0) & df[col].notna()).sum()
        lines.append(f"| {col} | {not_null / n * 100:.2f}% | {not_zero / n * 100:.2f}% |")
    lines.append("")

    # === 2. mode 区分度（Kruskal-Wallis） ===
    lines.append("## 2. mode 区分度（Kruskal-Wallis H 检验）")
    lines.append("")
    lines.append("| 字段 | H 值 | p 值 | 显著性 |")
    lines.append("|---|---|---|---|")
    mode_col = df["annotated_mode"]
    regression_cols = [
        "pitch_hz", "loudness_db", "duration_s", "hnr", "spectral_tilt",
        "lt_2500", "lt_3500", "lt_5000", "lt_8000",
        "alpha_ratio", "singer_formant",
    ]
    for col in regression_cols:
        if col not in df.columns:
            continue
        groups = [
            df.loc[mode_col == m, col].dropna().values
            for m in ["Neutral", "Curbing", "Overdrive", "Edge"]
            if (mode_col == m).sum() > 0
        ]
        groups = [g for g in groups if len(g) > 0]
        if len(groups) < 2:
            continue
        # skip if all identical
        try:
            h, p = kruskal(*groups)
            sig = "✅ p<0.001" if p < 0.001 else ("✅ p<0.05" if p < 0.05 else "❌ n.s.")
            lines.append(f"| {col} | {h:.2f} | {p:.2e} | {sig} |")
        except ValueError:
            lines.append(f"| {col} | NaN | NaN | ⚠️ all identical |")
    lines.append("")

    # === 3. 物理一致性 ===
    lines.append("## 3. 物理一致性（Spearman 相关系数）")
    lines.append("")
    lines.append("理论预期：α-ratio 越高 → LTAS 高频（5 kHz）越高（正相关）")
    lines.append("理论预期：HNR 越高 → spectral_tilt 越小（pressed 高 HNR + 倾斜小）")
    lines.append("")
    lines.append("| 字段对 | ρ (Spearman) | 预期方向 |")
    lines.append("|---|---|---|")
    pairs = [
        ("alpha_ratio", "lt_5000", "+"),
        ("alpha_ratio", "lt_2500", "+"),
        ("hnr", "spectral_tilt", "−"),
        ("singer_formant", "lt_3500", "+"),
    ]
    for a, b, expected in pairs:
        if a in df.columns and b in df.columns:
            valid = df[[a, b]].dropna()
            if len(valid) > 100:
                rho = valid[a].corr(valid[b], method="spearman")
                direction = "✅" if (expected == "+" and rho > 0) or (expected == "−" and rho < 0) else "❌"
                lines.append(f"| {a} vs {b} | {rho:.3f} | {direction} {expected} |")
    lines.append("")

    # === 4. 4-mode 各 head 均值对照表 ===
    lines.append("## 4. 4-mode 各 head 均值对照表")
    lines.append("")
    lines.append("| 字段 | Neutral | Curbing | Overdrive | Edge |")
    lines.append("|---|---|---|---|---|")
    for col in regression_cols:
        if col not in df.columns:
            continue
        means = []
        for m in ["Neutral", "Curbing", "Overdrive", "Edge"]:
            mask = mode_col == m
            if mask.sum() == 0:
                means.append("N/A")
            else:
                mean = df.loc[mask, col].mean()
                means.append(f"{mean:.2f}")
        lines.append(f"| {col} | {means[0]} | {means[1]} | {means[2]} | {means[3]} |")
    lines.append("")

    # === 写入 ===
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")
    print(f"written: {args.report}")


if __name__ == "__main__":
    main()