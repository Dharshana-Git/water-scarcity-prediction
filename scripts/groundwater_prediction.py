import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Load the dataset
df = pd.read_csv(r"../data/final_merged_chennai_adjusted.csv")

# Step 2: Features and target
X = df.drop(columns=["Date", "Water Level (m bgl)"])
y = df["Water Level (m bgl)"]

# Step 3: Split into train and test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 4: Train the model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Step 5: Evaluate the model
y_pred = model.predict(X_test)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("RMSE:", round(rmse, 4))
print("R² Score:", round(r2, 4))

# Optional: Plot actual vs predicted
plt.figure(figsize=(10,5))
plt.plot(y_test.values[:50], label="Actual", marker='o')
plt.plot(y_pred[:50], label="Predicted", marker='x')
plt.legend()
plt.title("Groundwater Level: Actual vs Predicted")
plt.xlabel("Sample Index")
plt.ylabel("Water Level (m bgl)")
plt.grid(True)
plt.tight_layout()
plt.show()
