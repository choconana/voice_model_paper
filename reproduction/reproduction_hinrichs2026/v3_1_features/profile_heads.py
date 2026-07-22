"""Profile each feature extractor head to find the slowest."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import pandas as pd
import librosa

from feature_extractors import (
    extract_pitch_hz,
    extract_loudness_db,
    extract_duration_s,
    extract_hnr,
    extract_spectral_tilt,
    extract_ltas_4bins,
    extract_alpha_ratio,
    extract_singer_formant,
    extract_wsn,
    extract_mps,
    extract_sffcc,
    extract_vowel_ipa,
)


def profile(label: str, fn, *args, n_repeat: int = 50, **kwargs):
    # warmup
    fn(*args, **kwargs)
    # time
    t0 = time.time()
    for _ in range(n_repeat):
        fn(*args, **kwargs)
    elapsed = (time.time() - t0) / n_repeat
    print(f"{label:35s}: {elapsed*1000:7.2f} ms/call  ({elapsed:.4f}s)")
    return elapsed


def main():
    # pick a real WAV from the dataset
    manifest = pd.read_csv(
        r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\outputs\manifest.csv"
    )
    row = manifest.iloc[0]
    wav_path = row["path"]
    print(f"loading: {wav_path}")

    # load once
    y, sr = librosa.load(wav_path, sr=16000, mono=True)
    print(f"y: {y.shape}, sr={sr}, duration={len(y)/sr:.2f}s")

    print(f"\n=== profile each head (50 repeats) ===")

    total_t = 0.0
    timings = []
    timings.append(("pitch_hz (Praat CPU)", profile("pitch_hz (Praat CPU)", extract_pitch_hz, y, sr)))
    timings.append(("loudness_db (pyloudnorm)", profile("loudness_db", extract_loudness_db, y, sr)))
    timings.append(("duration_s", profile("duration_s", extract_duration_s, y, sr)))
    timings.append(("hnr (Praat)", profile("hnr (Praat)", extract_hnr, y, sr)))
    timings.append(("spectral_tilt (pyin+FFT)", profile("spectral_tilt", extract_spectral_tilt, y, sr)))
    timings.append(("ltas_4bins (scipy)", profile("ltas_4bins", extract_ltas_4bins, y, sr)))
    timings.append(("alpha_ratio (scipy)", profile("alpha_ratio", extract_alpha_ratio, y, sr)))
    timings.append(("singer_formant", profile("singer_formant", extract_singer_formant, y, sr)))
    timings.append(("wsn (GPU kymatio.torch)", profile("wsn (GPU)", extract_wsn, y, sr)))
    timings.append(("mps (FFT)", profile("mps", extract_mps, y, sr)))
    timings.append(("sffcc (librosa)", profile("sffcc", extract_sffcc, y, sr)))

    print(f"\n=== sorted by time ===")
    timings.sort(key=lambda x: -x[1])
    total = sum(t for _, t in timings)
    for label, t in timings:
        pct = t / total * 100
        bar = "#" * int(pct / 2)
        print(f"  {label:35s}: {t*1000:7.2f}ms ({pct:5.1f}%) {bar}")
    print(f"  {'TOTAL':35s}: {total*1000:7.2f}ms")


if __name__ == "__main__":
    main()