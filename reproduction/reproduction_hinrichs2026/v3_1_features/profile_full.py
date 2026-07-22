"""Full pipeline profile after spectral_tilt optimization."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pandas as pd

from feature_extractors import (
    extract_pitch_hz,
    extract_loudness_db,
    extract_duration_s,
    extract_hnr,
    extract_spectral_tilt,  # NEW: parselmouth
    extract_ltas_4bins,
    extract_alpha_ratio,
    extract_singer_formant,
    extract_wsn,  # NEW: GPU
    extract_mps,
    extract_sffcc,
    extract_vowel_ipa,
    extract_mic_id,
    extract_singer_id,
)


def main():
    manifest = pd.read_csv(
        r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\outputs\manifest.csv"
    )

    rows = manifest.head(50).to_dict(orient="records")
    n = len(rows)

    import librosa
    t0 = time.time()
    for row in rows:
        wav_path = row["path"]
        y, sr = librosa.load(wav_path, sr=16000, mono=True)
        subject = row["subject"]
        source = row["source"]

        extract_pitch_hz(y, sr)
        extract_loudness_db(y, sr)
        extract_duration_s(y, sr)
        extract_hnr(y, sr)
        extract_spectral_tilt(y, sr)
        lt_high = extract_ltas_4bins(y, sr)
        extract_alpha_ratio(y, sr)
        extract_singer_formant(y, sr)
        extract_wsn(y, sr)
        extract_mps(y, sr)
        extract_sffcc(y, sr)
        extract_vowel_ipa(wav_path)
        extract_mic_id(source)
        extract_singer_id(subject)

    elapsed = time.time() - t0
    print(f"=== Full extract (optimized) on {n} WAVs ===")
    print(f"single-thread: {elapsed:.1f}s = {elapsed/n*1000:.1f}ms/WAV")
    print(f"projected single-thread: {elapsed*13335/n/60:.0f} min for 13335 WAVs")
    print(f"projected n_jobs=4: {elapsed*13335/n/4/60:.0f} min for 13335 WAVs")


if __name__ == "__main__":
    main()