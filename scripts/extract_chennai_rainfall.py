import pandas as pd

# Load Tamil Nadu full rainfall dataset
df = pd.read_csv("../data/TN_rainfall_cleaned.csv")

# Filter only for Chennai
chennai_df = df[df["DISTRICT"].str.lower() == "chennai"]

# Save as Chennai-specific file
chennai_df.to_csv("../data/chennai_rainfall.csv", index=False)

print("✅ Chennai rainfall data extracted and saved as 'chennai_rainfall.csv'")
