"""Check hnr/loudness after patch."""
import pandas as pd

df = pd.read_parquet(
    r"D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\v3_1_features\outputs\features_hinrichs_v3_1.parquet"
)
print(f"rows: {len(df)}")
print(f"hnr: NaN={df['hnr'].isna().sum()} -200={(df['hnr']==-200).sum()} "
      f"mean={df['hnr'].mean():.2f} std={df['hnr'].std():.2f} "
      f"min={df['hnr'].min():.2f} max={df['hnr'].max():.2f}")
print(f"loudness: NaN={df['loudness_db'].isna().sum()} -inf={(df['loudness_db']==-float('inf')).sum()} "
      f"mean={df['loudness_db'].mean():.2f} std={df['loudness_db'].std():.2f} "
      f"min={df['loudness_db'].min():.2f}")