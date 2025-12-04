import pandas as pd

X_train = pd.read_csv('../data/X_train.csv')
print("Training Features:")
print(list(X_train.columns))
print("Total:", len(X_train.columns))
