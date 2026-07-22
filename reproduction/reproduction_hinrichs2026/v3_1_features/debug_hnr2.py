"""Debug HNR v2: try different maxFreq."""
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
print(f"=== {wav_path} ===")

y, sr = librosa.load(wav_path, sr=16000, mono=True)
print(f"y dur={len(y)/sr:.2f}s")

snd = parselmouth.Sound(y, sampling_frequency=sr)

# Praat requirement: maxFreq / (periodsPerWindow) >= minimumPitch
# so: minimumPitch <= maxFreq / periodsPerWindow
configs = [
    # timeStep, minPitch, periodsPerWindow, maxFreq
    (0.01, 75, 1.0, 5000.0),
    (0.01, 75, 1.0, 1000.0),
    (0.01, 75, 1.0, 500.0),
    (0.01, 75, 1.0, 300.0),
    (0.01, 75, 1.0, 150.0),  # very low
    (0.01, 75, 1.0, 800.0),
    (0.01, 75, 4.0, 800.0),
]

for config in configs:
    try:
        h = call(snd, "To Harmonicity (cc)", *config)
        vals = h.values
        valid = vals[~np.isnan(vals)]
        med = np.median(valid) if len(valid) > 0 else float("nan")
        print(f"  config {config}: shape={vals.shape}, valid={len(valid)}, median={med:.2f}")
    except Exception as e:
        msg = str(e).encode("ascii", "replace").decode("ascii")
        msg = msg.replace("\ufffd", "?")[:120]
        print(f"  config {config}: ERROR: {msg}")