"""Full pipeline speed benchmark with GPU WSN."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pandas as pd
from feature_extractors import extract_all_features


def main():
    manifest = Path(r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\outputs\manifest.csv")
    df = pd.read_csv(manifest)
    rows = df.head(10).to_dict(orient="records")

    t0 = time.time()
    for row in rows:
        bag = extract_all_features(row["path"], row["subject"], row["source"])
    elapsed = time.time() - t0
    rate = elapsed / len(rows)
    eta_min = rate * 13335 / 60
    print(f"10 WAVs in {elapsed:.1f}s = {rate:.2f}s/WAV")
    print(f"estimated total: {eta_min:.1f} minutes ({eta_min / 60:.2f} hours)")
    print(f"with 4 jobs: {eta_min / 4:.1f} minutes ({eta_min / 4 / 60:.2f} hours)")


if __name__ == "__main__":
    main()