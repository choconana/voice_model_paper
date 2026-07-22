"""Smoke test HNR fix."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import librosa
import parselmouth

from feature_extractors import extract_hnr

manifest_path = Path(
    r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\outputs\manifest.csv"
)
import pandas as pd

df = pd.read_csv(manifest_path)
print("test 5 WAVs:")
import parselmouth
from parselmouth.praat import call

for i, row in df.head(5).iterrows():
    y, sr = librosa.load(row["path"], sr=16000, mono=True)
    snd = parselmouth.Sound(y, sampling_frequency=sr)
    h_raw = call(snd, "To Harmonicity (cc)", 0.01, 75.0, 4.5, 1.0)
    vals = h_raw.values
    valid = vals[~np.isnan(vals)]
    valid_0_1 = valid[(valid > 0) & (valid < 1)]
    print(f"  {row['annotated_mode']:12s} {row['file'][:30]:30s} "
          f"raw.shape={vals.shape} valid={len(valid)} in(0,1)={len(valid_0_1)} "
          f"min={valid.min():.3f} max={valid.max():.3f} med={np.median(valid):.3f}")
    h = extract_hnr(y, sr)
    print(f"    HNR(dB)={h:.2f}")