"""Check partial data from old slow run."""
import pandas as pd

path = r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\v3_1_features\outputs\features_v3_1_slow_partial.parquet"
df = pd.read_parquet(path)
print(f"slow partial: {len(df)} rows")
print(f"modes: {df['annotated_mode'].value_counts().to_dict()}")
print(f"wsn_0: nonnull = {df['wsn_0'].notna().sum()}")
print(f"all cols: {df.columns.tolist()[:15]}")