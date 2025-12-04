import joblib
model = joblib.load("../models/groundwater_model_xgb.pkl")
print(model.get_booster().feature_names)
