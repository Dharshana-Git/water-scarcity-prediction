import pandas as pd

# Skip metadata rows
df = pd.read_csv("../data/POWER_Point_Monthly_20150101_20241231_013d05N_080d26E_LST.csv", skiprows=13)

# Save the cleaned version
df.to_csv("../data/chennai_climate_cleaned.csv", index=False)

print("✅ Cleaned Chennai climate data saved!")
