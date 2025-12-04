# scripts/clean_industrial_usage.py

import pandas as pd
import os

# Make sure the 'data' directory exists
os.makedirs("data", exist_ok=True)

# Load raw water consumption data
df = pd.read_csv("../data/WaterConsumptionChennaiason31Jan2019.csv")

# Select relevant columns
df = df[[
    "Zone Name", 
    "Water usage or Domestic Water Consumption (litres/day)", 
    "%age of Area with water supply network"
]]

# Rename for clarity
df.columns = ["Zone", "WaterSupplied_LPD", "Area_Covered_Percent"]

# Drop any missing or blank zones
df = df.dropna(subset=["Zone"])

# Save cleaned version
df.to_csv("../data/industrial_water_cleaned.csv", index=False)
print("✅ Industrial water consumption data cleaned and saved!")
