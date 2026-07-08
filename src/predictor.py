import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

def train_yield_model(df, crop="yield_wheat_tons"):
    features = ["rainfall_mm", "temperature_c", "groundwater_level", "soil_quality"]
    X = df[features]
    y = df[crop]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    return model, mae, r2

def predict_next_year(model, rainfall, temperature, groundwater, soil_quality):
    input_data = pd.DataFrame([{
        "rainfall_mm": rainfall,
        "temperature_c": temperature,
        "groundwater_level": groundwater,
        "soil_quality": soil_quality
    }])
    prediction = model.predict(input_data)[0]
    return max(0, round(prediction, 1))

def train_water_stress_model(df):
    features = ["rainfall_mm", "temperature_c", "groundwater_level", "soil_quality"]
    X = df[features]
    y = df["water_stress_index"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    return model, mae, r2