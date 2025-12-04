import pandas as pd
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor
import joblib
import os

# Load updated dataset
df = pd.read_csv("../data/final_merged_chennai_adjusted.csv")

# Rename target column if needed
df = df.rename(columns={"Water Level (m bgl)": "groundwater_level"})

# Drop rows with missing values just in case
df = df.dropna()

# Feature columns (exclude Date and groundwater_level)
X = df.drop(["Date", "groundwater_level"], axis=1)
y = df["groundwater_level"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = XGBRegressor(n_estimators=100, learning_rate=0.1, max_depth=5, random_state=42)
model.fit(X_train, y_train)

# Save model to model/ folder
model_path = "../models/xgboost_model.pkl"
os.makedirs(os.path.dirname(model_path), exist_ok=True)
joblib.dump(model, model_path)

print("✅ Model trained and saved as model/xgboost_model.pkl")
