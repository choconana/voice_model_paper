"""Debug HNR v3: try Praat default (no args)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import librosa
import parselmouth
from parselmouth.praat import call

manifest_path = Path(
    r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\outputs\manifest.csv"
)
import pandas as pd

df = pd.read_csv(manifest_path)
row = df.iloc[0]
wav_path = row["path"]

y, sr = librosa.load(wav_path, sr=16000, mono=True)
snd = parselmouth.Sound(y, sampling_frequency=sr)

# Praat default args for To Harmonicity (cc):
print("Using Praat default args:")
try:
    h = call(snd, "To Harmonicity (cc)", 0.01, 75.0, 4.5, 5000.0, 1.0)
    # ^ maybe extra args?
    vals = h.values
    valid = vals[~np.isnan(vals)]
    print(f"shape={vals.shape}, valid={len(valid)}, med={np.median(valid):.2f}")
except Exception as e:
    msg = str(e).encode("ascii", "replace").decode("ascii").replace("\ufffd", "?")[:200]
    print(f"ERROR: {msg}")

# Try without maxFreq argument:
print("\nWithout maxFreq:")
for config in [
    (0.01, 75.0, 4.5),  # Praat default signature
    (0.01, 75.0, 4.5, 1.0),  # 4-arg version
    (0.01, 75.0, 4.5, 5000.0),
    (0.01, 75.0, 1.0, 5000.0),
    (0.01, 75.0, 6.0, 5000.0),
    (0.01, 75.0, 4.5, 5000.0, 1.0),
]:
    try:
        h = call(snd, "To Harmonicity (cc)", *config)
        vals = h.values
        valid = vals[~np.isnan(vals)]
        print(f"  {config}: shape={vals.shape}, valid={len(valid)}, med={np.median(valid):.2f}")
    except Exception as e:
        msg = str(e).encode("ascii", "replace").decode("ascii").replace("\ufffd", "?")[:100]
        print(f"  {config}: ERROR: {msg}")