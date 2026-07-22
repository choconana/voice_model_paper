"""Debug HNR v4: try with lower minPitch and different settings."""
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

# Find a WAV with strong voicing by checking f0 first
for i, row in df.head(10).iterrows():
    wav_path = row["path"]
    y, sr = librosa.load(wav_path, sr=16000, mono=True)

    snd = parselmouth.Sound(y, sampling_frequency=sr)

    # check f0 first
    pitch = call(snd, "To Pitch", 0.01, 75.0, 500.0)
    f0_vals = pitch.selected_array["frequency"]
    voiced = f0_vals[f0_vals > 0]
    f0_med = np.median(voiced) if len(voiced) > 0 else -1
    print(f"\n{i}: {row['annotated_mode']:12s} dur={len(y)/sr:.2f}s f0_med={f0_med:.1f}Hz")

    # try various HNR configs
    for config in [
        (0.01, 60.0, 4.5, 1.0),
        (0.01, 75.0, 1.0, 1.0),
        (0.01, 75.0, 6.0, 1.0),
        (0.005, 75.0, 4.5, 1.0),
        (0.01, 75.0, 4.5, 0.0),
    ]:
        try:
            h = call(snd, "To Harmonicity (cc)", *config)
            vals = h.values.flatten()
            valid = vals[vals > -100]
            med = np.median(valid) if len(valid) > 0 else float("nan")
            print(f"    {config}: med_HNR={med:.2f} (valid={len(valid)}/{len(vals)})")
        except Exception as e:
            msg = str(e).encode("ascii", "replace").decode("ascii").replace("\ufffd", "?")[:80]
            print(f"    {config}: ERROR: {msg}")
    if i >= 2:
        break