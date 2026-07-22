"""Inspect an audio file."""
import os
import librosa

path = r"D:\projects\codes\voice_models\Retrieval-based-Voice-Conversion-WebUI\cvt_analyse\hinrichs_mixed\instrument_M500003uEbEr0jcW7c.mp3.reformatted.wav_10.mp3"
print(f"size: {os.path.getsize(path)/1024/1024:.2f} MB")
y, sr = librosa.load(path, sr=16000, mono=True)
print(f"duration: {len(y)/sr:.2f}s ({len(y)/sr/60:.1f}min)")
print(f"sr={sr}, n_samples={len(y)}")