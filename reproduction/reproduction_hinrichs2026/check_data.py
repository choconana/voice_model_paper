"""Check manifest and features parquet columns."""
import pandas as pd

manifest = pd.read_csv(
    r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\outputs\manifest.csv"
)
print(f"manifest: {len(manifest)} rows")
print(f"cols: {manifest.columns.tolist()}")
print(f"subjects: {manifest['subject'].value_counts().to_dict()}")
print(f"sources: {manifest['source'].value_counts().to_dict()}")
print(f"annotated_mode: {manifest['annotated_mode'].value_counts().to_dict()}")

features = pd.read_parquet(
    r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\v3_1_features\outputs\features_hinrichs_v3_1.parquet"
)
print(f"\nfeatures: {len(features)} rows × {len(features.columns)} cols")
print(f"cols: {features.columns.tolist()}")
print(f"\nwsn cols: {[c for c in features.columns if c.startswith('wsn_')][:5]} ... {len([c for c in features.columns if c.startswith('wsn_')])}")
print(f"mps cols: {len([c for c in features.columns if c.startswith('mps_')])}")
print(f"sffcc cols: {len([c for c in features.columns if c.startswith('sffcc_')])}")