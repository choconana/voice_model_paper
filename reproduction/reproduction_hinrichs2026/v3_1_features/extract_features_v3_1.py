"""
v3.1 14 维算法 ground truth 抽取主入口
======================================

输入：Hinrichs 2026 数据集 (Zenodo 14276415) manifest.csv
输出：features_hinrichs_v3_1.parquet (13,335 × 14 维) + features_hinrichs_v3_1.csv

Usage:
    python extract_features_v3_1.py \
        --manifest ../outputs/manifest.csv \
        --output-dir ./outputs

特性:
    ✅ 并行抽取（joblib 多核）
    ✅ 断点续跑（每 1000 个 WAV 写一次 intermediate）
    ✅ 进度条（tqdm）
    ✅ 失败 WAV 单独记录到 failed_wavs.csv
    ✅ 摘要统计（feature 覆盖率、缺失率）
"""

from __future__ import annotations

import argparse
import sys
import time
import traceback
from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd
from tqdm import tqdm

# 把当前目录加进 path 让 import feature_extractors 可用
sys.path.insert(0, str(Path(__file__).resolve().parent))
from feature_extractors import FeatureBag, extract_all_features  # noqa: E402


# ----------------------------------------------------------------------------
# 单条抽取
# ----------------------------------------------------------------------------

def _extract_one(row: dict) -> Optional[dict]:
    """对单个 WAV 抽取 14 head，失败返回 None。"""
    try:
        bag = extract_all_features(
            wav_path=row["path"],
            subject=row["subject"],
            source=row["source"],
        )
        if bag is None:
            return None
        return {
            "path": row["path"],
            "file": row["file"],
            "production_id": row["production_id"],
            "subject": row["subject"],
            "source": row["source"],
            "annotated_mode": row["annotated_mode"],
            "nominal_mode": row["nominal_mode"],
            # 11 维回归
            "pitch_hz": bag.pitch_hz,
            "loudness_db": bag.loudness_db,
            "duration_s": bag.duration_s,
            "hnr": bag.hnr,
            "spectral_tilt": bag.spectral_tilt,
            "lt_2500": float(bag.lt_high[0]),
            "lt_3500": float(bag.lt_high[1]),
            "lt_5000": float(bag.lt_high[2]),
            "lt_8000": float(bag.lt_high[3]),
            "alpha_ratio": bag.alpha_ratio,
            "singer_formant": bag.singer_formant,
            # 3 维深度特征
            **{f"wsn_{i}": float(bag.wsn[i]) for i in range(len(bag.wsn))},
            **{f"mps_{i}": float(bag.mps[i]) for i in range(len(bag.mps))},
            **{f"sffcc_{i}": float(bag.sffcc[i]) for i in range(len(bag.sffcc))},
            # 3 维离散辅助
            "vowel_ipa": bag.vowel_ipa,
            "mic_id": bag.mic_id,
            "singer_id": bag.singer_id,
        }
    except Exception as e:
        return {"__error__": str(e), "path": row["path"]}


# ----------------------------------------------------------------------------
# 主入口
# ----------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--manifest",
        type=Path,
        required=True,
        help="manifest.csv 路径",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True,
        help="输出目录",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="只跑前 N 个 WAV（调试用，None 跑全部）",
    )
    parser.add_argument(
        "--checkpoint-every",
        type=int,
        default=500,
        help="每 N 个 WAV 写一次 intermediate parquet（默认 500）",
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="断点续跑：跳过已抽取的 WAV（基于 intermediate parquet）",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    # 1. 读 manifest
    df = pd.read_csv(args.manifest)
    if args.limit:
        df = df.head(args.limit)
    print(f"manifest_rows={len(df)}")
    print(f"annotated_modes={df['annotated_mode'].value_counts().to_dict()}")
    print(f"sources={df['source'].value_counts().to_dict()}")
    print(f"subjects={df['subject'].value_counts().to_dict()}")

    # 2. 断点续跑：跳过已抽的
    checkpoint_path = args.output_dir / "features_hinrichs_v3_1.intermediate.parquet"
    done_paths: set[str] = set()
    if args.resume and checkpoint_path.exists():
        done_df = pd.read_parquet(checkpoint_path)
        done_paths = set(done_df["path"].tolist())
        print(f"resume: skip {len(done_paths)} already done")

    rows_all = df.to_dict(orient="records")
    rows_todo = [r for r in rows_all if r["path"] not in done_paths]
    print(f"start_extract total={len(rows_todo)} (skip {len(done_paths)})")
    t0 = time.time()

    # 3. 单进程顺序抽取（GPU 上下文不需要多进程，每个 WAV 串行跑 GPU WSN）
    results: list[dict] = []
    failed: list[dict] = []
    if args.resume and checkpoint_path.exists():
        results = pd.read_parquet(checkpoint_path).to_dict(orient="records")

    for i, row in enumerate(
        tqdm(rows_todo, desc="Extracting features", smoothing=0.1)
    ):
        result = _extract_one(row)
        if result is None:
            failed.append({"path": row["path"], "reason": "returned None"})
        elif "__error__" in result:
            failed.append({"path": result["path"], "reason": result["__error__"]})
        else:
            results.append(result)

        # 断点续跑
        if (i + 1) % args.checkpoint_every == 0:
            _write_intermediate(results, failed, checkpoint_path)
            elapsed = time.time() - t0
            rate = (i + 1) / elapsed
            eta = (len(rows_todo) - i - 1) / rate if rate > 0 else 0
            tqdm.write(
                f"checkpoint: {i+1}/{len(rows_todo)} "
                f"success={len(results)} failed={len(failed)} "
                f"elapsed={elapsed:.0f}s rate={rate:.2f}/s eta={eta:.0f}s"
            )

    # 4. 最终输出
    out_df = pd.DataFrame(results)
    out_csv = args.output_dir / "features_hinrichs_v3_1.csv"
    out_parquet = args.output_dir / "features_hinrichs_v3_1.parquet"
    out_df.to_csv(out_csv, index=False)
    out_df.to_parquet(out_parquet, index=False)
    print(f"\nwritten: {out_csv} ({len(out_df)} rows)")
    print(f"written: {out_parquet}")

    failed_df = pd.DataFrame(failed)
    if len(failed_df) > 0:
        failed_csv = args.output_dir / "failed_wavs.csv"
        failed_df.to_csv(failed_csv, index=False)
        print(f"failed: {failed_csv} ({len(failed_df)} rows)")
    else:
        print("failed: 0 rows (perfect!)")

    # 5. 摘要统计
    print(f"\n=== Summary ===")
    print(f"total: {len(rows_all)}")
    print(f"success: {len(results)} ({len(results) / len(rows_all) * 100:.2f}%)")
    print(f"failed: {len(failed)}")
    print(f"elapsed: {time.time() - t0:.0f}s")

    if len(out_df) > 0:
        print(f"\n=== Feature coverage ===")
        for col in ["pitch_hz", "loudness_db", "hnr", "spectral_tilt",
                    "alpha_ratio", "singer_formant", "lt_2500"]:
            valid = out_df[col].notna() & (out_df[col] != 0)
            print(f"  {col}: {valid.sum()} / {len(out_df)} "
                  f"({valid.sum() / len(out_df) * 100:.2f}%)")

    # 清理 intermediate
    if checkpoint_path.exists():
        checkpoint_path.unlink()
        print(f"cleaned: {checkpoint_path}")


def _write_intermediate(results: list[dict], failed: list[dict], path: Path) -> None:
    if len(results) == 0:
        return
    df = pd.DataFrame(results)
    df.to_parquet(path, index=False)


if __name__ == "__main__":
    main()