import pandas as pd
from sklearn.preprocessing import StandardScaler

def encode_categorical_features(df, cat_columns):
    """
    One‑hot encode categorical columns.
    Returns a DataFrame with dummy columns (no prefix needed).
    """
    return pd.get_dummies(df[cat_columns])   # ← no 'prefix' argument!

def scale_numerical_features(df, num_columns, scaler=None):
    """
    Standardize numerical features.
    Returns (scaled_array, scaler).
    """
    if scaler is None:
        scaler = StandardScaler()
        scaled = scaler.fit_transform(df[num_columns])
    else:
        scaled = scaler.transform(df[num_columns])
    return scaled, scaler