import pandas as pd
import matplotlib.pyplot as plt
import os

# Load data
file_path = os.path.join("..", "data", "TN_rainfall_cleaned.csv")
df = pd.read_csv(file_path)

# Convert from wide format to long format
df_long = pd.melt(df, 
                  id_vars=["DISTRICT", "Rainfall Severity"], 
                  value_vars=[col for col in df.columns if "WEEK" in col],
                  var_name="Week", value_name="Rainfall")

# Plot for a few districts (you can later loop through all)
districts = df_long["DISTRICT"].unique()[:4]  # first 4 districts

for district in districts:
    dist_df = df_long[df_long["DISTRICT"] == district]
    plt.figure(figsize=(10, 5))
    plt.plot(dist_df["Week"], dist_df["Rainfall"], marker='o')
    plt.title(f"Weekly Rainfall in {district}")
    plt.xlabel("Week")
    plt.ylabel("Rainfall (mm)")
    plt.xticks(rotation=45)
    plt.grid(True)
    
    # Save plots
    save_path = os.path.join("..", "visuals", f"{district}_rainfall_plot.png")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()

print("✅ Rainfall plots saved in the 'visuals' folder!")
