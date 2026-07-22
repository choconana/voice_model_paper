"""Resume: 用旧 partial data + 快速版抽取剩下 ~2835 个 WAV.

策略：
  1. 旧 partial data 直接复用 (10500 行)
  2. 只对剩下的 WAV 跑快速版（spectral_tilt 加速 + GPU WSN batch）
  3. 合并输出最终 parquet/csv
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))

from feature_extractors import (  # noqa: E402
    extract_pitch_hz,
    extract_loudness_db,
    extract_duration_s,
    extract_hnr,
    extract_spectral_tilt,
    extract_ltas_4bins,
    extract_alpha_ratio,
    extract_singer_formant,
    extract_mps,
    extract_sffcc,
    extract_wsn,
    extract_vowel_ipa,
    extract_mic_id,
    extract_singer_id,
)


# ----------------------------------------------------------------------------
# 旧 partial 是用 extract_features_v3_1.py 写的，列已经齐全
# 只需要继续用 extract_features_v3_1_fast.py 的加速方式跑剩下部分
# ----------------------------------------------------------------------------

def extract_one(row: dict) -> Optional[dict]:
    """对单个 WAV 抽取全部 14 head (CPU 部分)。"""
    import librosa
    try:
        wav_path = row["path"]
        subject = row["subject"]
        source = row["source"]
        y, sr = librosa.load(wav_path, sr=16000, mono=True)

        lt_high = extract_ltas_4bins(y, sr)
        mps = extract_mps(y, sr)
        sffcc = extract_sffcc(y, sr)
        wsn = extract_wsn(y, sr)

        return {
            "path": wav_path,
            "file": row["file"],
            "production_id": row["production_id"],
            "subject": subject,
            "source": source,
            "annotated_mode": row["annotated_mode"],
            "nominal_mode": row["nominal_mode"],
            "pitch_hz": extract_pitch_hz(y, sr),
            "loudness_db": extract_loudness_db(y, sr),
            "duration_s": extract_duration_s(y, sr),
            "hnr": extract_hnr(y, sr),
            "spectral_tilt": extract_spectral_tilt(y, sr),
            "lt_2500": float(lt_high[0]),
            "lt_3500": float(lt_high[1]),
            "lt_5000": float(lt_high[2]),
            "lt_8000": float(lt_high[3]),
            "alpha_ratio": extract_alpha_ratio(y, sr),
            "singer_formant": extract_singer_formant(y, sr),
            **{f"wsn_{i}": float(wsn[i]) for i in range(64)},
            **{f"mps_{i}": float(mps[i]) for i in range(len(mps))},
            **{f"sffcc_{i}": float(sffcc[i]) for i in range(len(sffcc))},
            "vowel_ipa": extract_vowel_ipa(wav_path),
            "mic_id": extract_mic_id(source),
            "singer_id": extract_singer_id(subject),
        }
    except Exception as e:
        return {"__error__": str(e), "path": row.get("path", "unknown")}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--partial", type=Path, required=True,
                        help="旧 partial parquet 路径 (10500 行)")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--n-jobs", type=int, default=4)
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    df_full = pd.read_csv(args.manifest)
    print(f"manifest: {len(df_full)} rows")

    df_partial = pd.read_parquet(args.partial)
    print(f"partial: {len(df_partial)} rows")

    # 找出还没抽的
    done_paths = set(df_partial["path"].tolist())
    df_todo = df_full[~df_full["path"].isin(done_paths)]
    print(f"todo: {len(df_todo)} rows")

    if len(df_todo) == 0:
        print("all done!")
        return

    # 跑剩下
    rows_todo = df_todo.to_dict(orient="records")
    t0 = time.time()
    print(f"\nstart resume extract: {len(rows_todo)} WAVs, n_jobs={args.n_jobs}")
    results = Parallel(n_jobs=args.n_jobs, verbose=1)(
        delayed(extract_one)(r) for r in rows_todo
    )

    # 合并
    new_rows = []
    failed = []
    for r in results:
        if r is None:
            failed.append({"reason": "None"})
            continue
        if "__error__" in r:
            failed.append(r)
            continue
        new_rows.append(r)

    df_new = pd.DataFrame(new_rows)
    df_full_result = pd.concat([df_partial, df_new], ignore_index=True)

    # 写最终输出
    out_csv = args.output_dir / "features_hinrichs_v3_1.csv"
    out_parquet = args.output_dir / "features_hinrichs_v3_1.parquet"
    df_full_result.to_csv(out_csv, index=False)
    df_full_result.to_parquet(out_parquet, index=False)
    print(f"\nwritten: {out_csv} ({len(df_full_result)} rows)")
    print(f"written: {out_parquet}")

    print(f"\nelapsed: {time.time() - t0:.0f}s ({len(rows_todo)} WAVs @ {args.n_jobs} jobs)")


if __name__ == "__main__":
    main()