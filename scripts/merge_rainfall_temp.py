import pandas as pd

# Load files
rainfall_df = pd.read_csv("../data/TN_rainfall_cleaned.csv")
temp_df = pd.read_csv("../data/tamilnadu_temp_cleaned.csv")

# Standardize column names for merging
rainfall_df["district"] = rainfall_df["DISTRICT"].str.lower().str.strip()
temp_df["district"] = temp_df["district"].str.lower().str.strip()

# Merge on 'district'
merged_df = pd.merge(rainfall_df, temp_df, on="district", how="inner")

# Save merged data
merged_df.to_csv("../data/merged_rainfall_temperature.csv", index=False)

print("✅ Merged successfully and saved as merged_rainfall_temperature.csv")
