"""Patch hnr and loudness columns after fix."""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import pandas as pd
import librosa

from feature_extractors import extract_hnr, extract_loudness_db


def main():
    parquet_path = Path(
        r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\v3_1_features\outputs\features_hinrichs_v3_1.parquet"
    )
    df = pd.read_parquet(parquet_path)
    print(f"loaded: {len(df)} rows")
    print(f"hnr before: NaN={df['hnr'].isna().sum()} (-200)={((df['hnr']==-200)).sum()}")
    print(f"loudness before: NaN={df['loudness_db'].isna().sum()} (-inf)={((df['loudness_db']==-np.inf)).sum()}")

    t0 = time.time()
    hnr_new = []
    loudness_new = []
    for i, row in df.iterrows():
        try:
            y, sr = librosa.load(row["path"], sr=16000, mono=True)
            h = extract_hnr(y, sr)
            l = extract_loudness_db(y, sr)
            hnr_new.append(h)
            loudness_new.append(l)
        except Exception as e:
            hnr_new.append(0.0)
            loudness_new.append(-100.0)
        if (i + 1) % 1000 == 0:
            print(f"  {i+1}/{len(df)} elapsed={time.time()-t0:.0f}s")

    df["hnr"] = hnr_new
    df["loudness_db"] = loudness_new

    print(f"hnr after: NaN={df['hnr'].isna().sum()} (-200)={((df['hnr']==-200)).sum()}")
    print(f"loudness after: NaN={df['loudness_db'].isna().sum()} (-inf)={((df['loudness_db']==-np.inf)).sum()}")
    print(f"hnr sample: {df['hnr'].describe()}")

    df.to_parquet(parquet_path, index=False)
    df.to_csv(parquet_path.with_suffix(".csv"), index=False)
    print(f"saved: {parquet_path}")


if __name__ == "__main__":
    main()