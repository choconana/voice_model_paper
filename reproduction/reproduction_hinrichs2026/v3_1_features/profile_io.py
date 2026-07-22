"""Profile IO vs computation."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import pandas as pd
import librosa


def main():
    manifest = pd.read_csv(
        r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\outputs\manifest.csv"
    )

    # profile on 100 WAVs
    rows = manifest.head(100).to_dict(orient="records")

    t_io = 0.0
    t_compute = 0.0
    from feature_extractors import extract_all_features

    for row in rows:
        path = row["path"]
        subject = row["subject"]
        source = row["source"]

        t0 = time.time()
        y, sr = librosa.load(path, sr=16000, mono=True)
        t_io += time.time() - t0

        t0 = time.time()
        extract_all_features(path, subject, source)
        t_compute += time.time() - t0

    n = len(rows)
    print(f"=== 100 WAVs profile ===")
    print(f"IO (librosa.load):     {t_io*1000/n:7.2f}ms/WAV  total={t_io:.1f}s")
    print(f"Compute (extract_*):   {t_compute*1000/n:7.2f}ms/WAV  total={t_compute:.1f}s")
    print(f"TOTAL:                 {(t_io+t_compute)*1000/n:7.2f}ms/WAV  total={t_io+t_compute:.1f}s")
    print(f"IO fraction:           {t_io/(t_io+t_compute)*100:.1f}%")
    print(f"Compute fraction:      {t_compute/(t_io+t_compute)*100:.1f}%")
    print()
    print(f"=== projected for 13335 WAVs ===")
    total_time = (t_io + t_compute) * 13335 / 100
    print(f"Estimated: {total_time/3600:.2f} hours ({total_time/60:.0f} min)")


if __name__ == "__main__":
    main()