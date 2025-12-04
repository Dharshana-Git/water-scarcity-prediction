import pandas as pd

# Load your groundwater CSV file
file_path = "../data/Chennai_Groundwater_2021_2024_Average.CSV"  # change this if your file has a different name
df = pd.read_csv(file_path)

# Step 1: Convert 'Date' to datetime format
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Step 2: Remove rows with missing or invalid dates or water levels
df = df.dropna(subset=['Date', 'Water Level (m bgl)'])

# Step 3: Sort the data by date
df = df.sort_values(by='Date')

# Step 4: Reset index after sorting
df = df.reset_index(drop=True)

# Optional: Round the water level values to 2 decimal places
df['Water Level (m bgl)'] = df['Water Level (m bgl)'].round(2)

# Save cleaned data
df.to_csv("../data/cleaned_groundwater_chennai.csv", index=False)

print("✅ Cleaned groundwater data saved as 'cleaned_groundwater_chennai.csv'")
