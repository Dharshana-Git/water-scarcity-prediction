# scripts/filter_chennai_temp.py

import pandas as pd

# Load full Tamil Nadu temperature dataset
df = pd.read_csv("data/tamilnadu_temp_cleaned.csv")

# Filter Chennai data
chennai_df = df[df['district'].str.lower() == 'chennai']

# Save Chennai-only temperature data
chennai_df.to_csv("data/chennai_temp.csv", index=False)
print("✅ Chennai temperature data saved as chennai_temp.csv")

