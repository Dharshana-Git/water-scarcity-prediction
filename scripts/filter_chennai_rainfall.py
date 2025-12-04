# scripts/filter_chennai_rainfall.py

import pandas as pd

# Load full Tamil Nadu rainfall dataset
df = pd.read_csv("data/TN_rainfall_cleaned.csv")

# Filter Chennai data
chennai_df = df[df['DISTRICT'].str.lower() == 'chennai']

# Save Chennai-only rainfall data
chennai_df.to_csv("data/chennai_rainfall.csv", index=False)
print("✅ Chennai rainfall data saved as chennai_rainfall.csv")
