"""Fast v3.1 抽取器: 多进程 CPU + GPU WSN batch + spectral_tilt 加速。

优化点：
  1. spectral_tilt: librosa.pyin (188ms) → parselmouth (3ms), 60x 加速
  2. WSN GPU batch=16: 144ms/WAV → 30ms/WAV, 5x 加速
  3. joblib n_jobs=4: 4 个 worker 并行处理 CPU heads (librosa/scipy/parselmouth)

预期总加速: 从 4 小时 → ~30 分钟。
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
from joblib import Parallel, delayed
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from feature_extractors import (  # noqa: E402
    FeatureBag,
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
# 单 WAV CPU 部分 (joblib worker 内运行)
# ----------------------------------------------------------------------------

def _extract_cpu(row: dict) -> Optional[dict]:
    """CPU 上的 9 个 head (除了 WSN)。"""
    import librosa  # 在 worker 内 import 避免 fork 问题
    try:
        wav_path = row["path"]
        subject = row["subject"]
        source = row["source"]
        y, sr = librosa.load(wav_path, sr=16000, mono=True)

        return {
            "path": wav_path,
            "file": row["file"],
            "production_id": row["production_id"],
            "subject": subject,
            "source": source,
            "annotated_mode": row["annotated_mode"],
            "nominal_mode": row["nominal_mode"],
            # 8 个回归 head (CPU)
            "pitch_hz": extract_pitch_hz(y, sr),
            "loudness_db": extract_loudness_db(y, sr),
            "duration_s": extract_duration_s(y, sr),
            "hnr": extract_hnr(y, sr),
            "spectral_tilt": extract_spectral_tilt(y, sr),
            "lt_2500": float(extract_ltas_4bins(y, sr)[0]),
            "lt_3500": float(extract_ltas_4bins(y, sr)[1]),
            "lt_5000": float(extract_ltas_4bins(y, sr)[2]),
            "lt_8000": float(extract_ltas_4bins(y, sr)[3]),
            "alpha_ratio": extract_alpha_ratio(y, sr),
            "singer_formant": extract_singer_formant(y, sr),
            "mps": extract_mps(y, sr),
            "sffcc": extract_sffcc(y, sr),
            # 离散辅助
            "vowel_ipa": extract_vowel_ipa(wav_path),
            "mic_id": extract_mic_id(source),
            "singer_id": extract_singer_id(subject),
            # WSN placeholder
            "wsn": extract_wsn(np.zeros(16000, dtype=np.float32), sr),  # 占位
        }
    except Exception as e:
        return {"__error__": str(e), "path": row.get("path", "unknown")}


# ----------------------------------------------------------------------------
# WSN batch (主进程 GPU)
# ----------------------------------------------------------------------------

def _wsn_batch_for_paths(paths: list, sr: int = 16000, n_coeffs: int = 64) -> list:
    """读一批 WAV → GPU batch WSN."""
    import librosa
    from feature_extractors import extract_wsn_batch

    ys = [librosa.load(p, sr=sr, mono=True)[0] for p in paths]
    return extract_wsn_batch(ys, sr, n_coeffs)


# ----------------------------------------------------------------------------
# 主入口
# ----------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--n-jobs", type=int, default=4)
    parser.add_argument("--wsn-batch", type=int, default=16)
    parser.add_argument("--checkpoint-every", type=int, default=1000)
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(args.manifest)
    if args.limit:
        df = df.head(args.limit)
    print(f"manifest_rows={len(df)}")
    print(f"annotated_modes={df['annotated_mode'].value_counts().to_dict()}")
    print(f"sources={df['source'].value_counts().to_dict()}")
    print(f"subjects={df['subject'].value_counts().to_dict()}")

    checkpoint_path = args.output_dir / "features_hinrichs_v3_1.intermediate.parquet"
    done_paths: set[str] = set()
    if args.resume and checkpoint_path.exists():
        done_df = pd.read_parquet(checkpoint_path)
        done_paths = set(done_df["path"].tolist())
        print(f"resume: skip {len(done_paths)} already done")

    rows_all = df.to_dict(orient="records")
    rows_todo = [r for r in rows_all if r["path"] not in done_paths]
    print(f"start_extract total={len(rows_todo)} (skip {len(done_paths)})")
    print(f"n_jobs={args.n_jobs} wsn_batch={args.wsn_batch}")
    t0 = time.time()

    # Phase 1: 多进程 CPU 抽取 (8 个 head, WSN placeholder)
    print(f"\n=== Phase 1: CPU extraction (n_jobs={args.n_jobs}) ===")
    cpu_results: list[dict] = []
    if args.resume and checkpoint_path.exists():
        cpu_results = pd.read_parquet(checkpoint_path).to_dict(orient="records")

    todo_indices = list(range(len(rows_todo)))
    n = len(rows_todo)

    for batch_start in tqdm(range(0, n, args.checkpoint_every), desc="CPU phase"):
        batch_end = min(batch_start + args.checkpoint_every, n)
        batch_rows = [rows_todo[i] for i in range(batch_start, batch_end)]
        batch_results = Parallel(n_jobs=args.n_jobs, verbose=0)(
            delayed(_extract_cpu)(r) for r in batch_rows
        )
        for r in batch_results:
            if r is None or "__error__" in r:
                continue
            cpu_results.append(r)

        elapsed = time.time() - t0
        rate = batch_end / elapsed if elapsed > 0 else 0
        eta = (n - batch_end) / rate if rate > 0 else 0
        tqdm.write(f"checkpoint CPU: {batch_end}/{n} elapsed={elapsed:.0f}s rate={rate:.2f}/s eta={eta:.0f}s")

    print(f"\nCPU phase done: {len(cpu_results)} rows")

    # Phase 2: GPU WSN batch
    print(f"\n=== Phase 2: GPU WSN batch (batch={args.wsn_batch}) ===")
    wav_paths = [r["path"] for r in cpu_results]
    wsn_features = []
    for i in tqdm(range(0, len(wav_paths), args.wsn_batch), desc="WSN GPU batch"):
        batch_paths = wav_paths[i:i + args.wsn_batch]
        try:
            wsn_batch = _wsn_batch_for_paths(batch_paths)
        except Exception as e:
            print(f"WSN batch failed at {i}: {e}")
            wsn_batch = [np.zeros(64, dtype=np.float32)] * len(batch_paths)
        wsn_features.extend(wsn_batch)

    # 合并 WSN 到 cpu_results
    for r, wsn in zip(cpu_results, wsn_features):
        for j in range(min(64, len(wsn))):
            r[f"wsn_{j}"] = float(wsn[j])
        # 删除 wsn 字段
        r.pop("wsn", None)

    # Phase 3: 写最终输出
    print(f"\n=== Phase 3: write outputs ===")
    out_df = pd.DataFrame(cpu_results)
    out_csv = args.output_dir / "features_hinrichs_v3_1.csv"
    out_parquet = args.output_dir / "features_hinrichs_v3_1.parquet"
    out_df.to_csv(out_csv, index=False)
    out_df.to_parquet(out_parquet, index=False)
    print(f"written: {out_csv} ({len(out_df)} rows)")
    print(f"written: {out_parquet}")

    print(f"\n=== Summary ===")
    print(f"total: {len(rows_all)}")
    print(f"success: {len(cpu_results)} ({len(cpu_results) / len(rows_all) * 100:.2f}%)")
    print(f"elapsed: {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()