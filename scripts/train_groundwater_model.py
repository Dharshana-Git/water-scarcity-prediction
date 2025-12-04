import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from xgboost import XGBRegressor

# 🎯 Raw features and target
base_features = [
    'PRECTOTCORR_SUM', 'RH2M', 'T2M', 'T2M_MAX', 'T2M_MIN',
    'INFLOW (Mcft/day)', 'OUTFLOW (Mcft/day)'
]
target = 'Water Level (m bgl)'

# 📂 Load the CSV
df = pd.read_csv("../data/final_merged_chennai_adjusted.csv")

# 🧮 Create derived features
df['Temp_Range'] = df['T2M_MAX'] - df['T2M_MIN']
df['Net_Reservoir_Flow'] = df['INFLOW (Mcft/day)'] - df['OUTFLOW (Mcft/day)']

# Final features after creating new columns
features = base_features + ['Temp_Range', 'Net_Reservoir_Flow']

# 🧹 Drop missing values
df.dropna(subset=features + [target], inplace=True)

# 🧠 Train/test split
X = df[features]
y = df[target]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 🚀 Train the XGBoost model
model = XGBRegressor(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=5,
    random_state=42
)
model.fit(X_train, y_train)

# 📈 Evaluate the model
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"✅ MSE: {mse:.4f}")
print(f"✅ R² Score: {r2:.4f}")

# 💾 Save the model
joblib.dump(model, "groundwater_model_xgb.pkl")
print("✅ Model saved as groundwater_model_xgb.pkl")
