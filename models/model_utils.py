import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder

def encode_categorical_features(df, cat_columns):
    """
    One‑hot encode categorical columns for Naïve Bayes.
    Returns a DataFrame with prefix added to column names.
    """
    return pd.get_dummies(df[cat_columns], prefix=cat_columns)

def scale_numerical_features(df, num_columns, scaler=None):
    """
    Standardize numerical features (zero mean, unit variance).
    If scaler is provided, use it for transformation; otherwise fit a new one.
    Returns (scaled_array, scaler).
    """
    if scaler is None:
        scaler = StandardScaler()
        scaled = scaler.fit_transform(df[num_columns])
    else:
        scaled = scaler.transform(df[num_columns])
    return scaled, scaler