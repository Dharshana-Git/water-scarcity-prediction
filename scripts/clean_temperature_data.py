import pandas as pd
from coord_to_district import map_to_district

# Step 1: Read the raw temperature CSV
df = pd.read_csv("../data/tamilnadu_max_temperature_2024.csv")

# Step 2: Add a new column 'district' using the mapping function
df["district"] = df.apply(lambda row: map_to_district(row["Latitude"], row["Longitude"]), axis=1)

# Step 3: Save the updated CSV
df.to_csv("../data/tamilnadu_temp_cleaned.csv", index=False)

print("✅ Temperature data cleaned and saved with district names!")
