"""Debug HNR."""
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

for i, row in df.head(3).iterrows():
    wav_path = row["path"]
    print(f"\n=== {wav_path} ===")
    y, sr = librosa.load(wav_path, sr=16000, mono=True)
    print(f"y shape={y.shape}, sr={sr}, dur={len(y)/sr:.2f}s")

    snd = parselmouth.Sound(y, sampling_frequency=sr)
    print(f"sound: dur={snd.duration:.2f}s")

    # try various Praat HNR configurations
    for config in [
        (0.01, 100, 4.0, sr / 2),
        (0.01, 75, 4.0, sr / 2),
        (0.01, 100, 1.0, sr / 2),
        (0.01, 160, 4.0, sr / 2),  # Praat 限制：minPitch >= sr/100
    ]:
        try:
            h = call(snd, "To Harmonicity (cc)", *config)
            vals = h.values
            valid = vals[~np.isnan(vals)]
            print(f"  config {config}: hnr.shape={vals.shape}, valid={len(valid)}, "
                  f"min={valid.min() if len(valid)>0 else 'N/A':.2f}, "
                  f"med={np.median(valid) if len(valid)>0 else 'N/A':.2f}, "
                  f"max={valid.max() if len(valid)>0 else 'N/A':.2f}")
        except Exception as e:
            print(f"  config {config}: ERROR {e}")