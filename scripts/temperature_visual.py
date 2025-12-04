import pandas as pd
import matplotlib.pyplot as plt
import os

# Load temperature data
file_path = os.path.join("..", "data", "tamilnadu_temp_cleaned.csv")
df = pd.read_csv(file_path)

# Just take a few (lat, lon) points for plotting
locations = df[["Latitude", "Longitude"]].drop_duplicates().head(4)

for _, row in locations.iterrows():
    lat, lon = row["Latitude"], row["Longitude"]
    loc_df = df[(df["Latitude"] == lat) & (df["Longitude"] == lon)]

    plt.figure(figsize=(10, 5))
    plt.plot(loc_df["date"], loc_df["Max_Temperature"], marker='o')
    plt.title(f"Temperature at ({lat}, {lon})")
    plt.xlabel("Date")
    plt.ylabel("Max Temperature (°C)")
    plt.xticks(rotation=45)
    plt.grid(True)
    
    # Save plot
    save_path = os.path.join("..", "visuals", f"temp_plot_{lat}_{lon}.png")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()

print("✅ Temperature plots saved in the 'visuals' folder!")
