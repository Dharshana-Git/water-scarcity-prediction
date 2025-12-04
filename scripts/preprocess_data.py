import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Load merged dataset
data = pd.read_csv('../data/final_merged_chennai.csv')

# Drop rows with missing or invalid values (like "-")
data.replace("-", pd.NA, inplace=True)
data.dropna(inplace=True)

# Convert columns to correct types if needed
data['Date'] = pd.to_datetime(data['Date'])

# Drop 'Date' column (not used directly for training)
data = data.drop(columns=['Date'])

# Set target variable
target = 'Water Level (m bgl)'
X = data.drop(columns=[target])
y = data[target]

# Feature scaling
scaler = StandardScaler()
X_scaled = pd.DataFrame(scaler.fit_transform(X), columns=X.columns)

# Split into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# Save processed files **with column names**
X_train.to_csv('../data/X_train.csv', index=False)
X_test.to_csv('../data/X_test.csv', index=False)
y_train.to_csv('../data/y_train.csv', index=False, header=True)
y_test.to_csv('../data/y_test.csv', index=False, header=True)

print("✅ Data preprocessing completed and saved with feature names!")