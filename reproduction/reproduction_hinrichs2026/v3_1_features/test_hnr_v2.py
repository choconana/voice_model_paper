"""Test HNR autocorrelation v2."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import librosa

from feature_extractors import extract_hnr

manifest_path = Path(
    r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\outputs\manifest.csv"
)
import pandas as pd

df = pd.read_csv(manifest_path)
print("test 10 WAVs (different modes):")
seen_modes = set()
for i, row in df.iterrows():
    if row["annotated_mode"] in seen_modes and len(seen_modes) >= 4:
        continue
    y, sr = librosa.load(row["path"], sr=16000, mono=True)
    h = extract_hnr(y, sr)
    print(f"  {row['annotated_mode']:12s} {row['file'][:40]:40s} HNR={h:.2f} dB")
    seen_modes.add(row["annotated_mode"])
    if len(seen_modes) >= 4 and i > 30:
        break