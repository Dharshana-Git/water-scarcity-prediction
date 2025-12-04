import pandas as pd
import joblib
import os

# 🔧 File Paths
DATA_PATH = "../data/final_merged_chennai_adjusted.csv"
MODEL_PATH = "../models/groundwater_model_xgb.pkl"
OUTPUT_PATH = "../data/predicted_groundwater.csv"

print("🔄 Loading dataset...")
df = pd.read_csv(DATA_PATH)

print("🧹 Cleaning and preparing data...")

# ✅ Features used in training
df['Temp_Range'] = df['T2M_MAX'] - df['T2M_MIN']
df['Net_Reservoir_Flow'] = df['INFLOW (Mcft/day)'] - df['OUTFLOW (Mcft/day)']
features = [
    'PRECTOTCORR_SUM', 'RH2M', 'T2M', 'T2M_MAX', 'T2M_MIN',
    'INFLOW (Mcft/day)', 'OUTFLOW (Mcft/day)',
    'Temp_Range', 'Net_Reservoir_Flow'
]

# Extract features for prediction
X = df[features]

print("🤖 Loading trained model...")
model = joblib.load(MODEL_PATH)

print("📈 Making predictions...")
df['Predicted_Groundwater_Level'] = model.predict(X)

print("💾 Saving predictions to CSV...")
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)

print("✅ Prediction completed! Output saved to:", OUTPUT_PATH)
