import joblib
import pandas as pd
from sklearn.naive_bayes import CategoricalNB
from sklearn.preprocessing import LabelEncoder

class DietClassifier:
    """
    Naïve Bayes classifier for diet type prediction.
    Handles categorical features via one‑hot encoding.
    """
    def __init__(self, alpha=1.0):
        self.model = CategoricalNB(alpha=alpha)  # Laplace smoothing
        self.encoder = LabelEncoder()
        self.feature_names = None   # list of column names after one‑hot encoding

    def train(self, X_cat, y):
        """
        X_cat : DataFrame of one‑hot encoded categorical features.
        y     : Series or list of target diet class labels.
        """
        self.feature_names = X_cat.columns.tolist()
        y_encoded = self.encoder.fit_transform(y)
        self.model.fit(X_cat, y_encoded)

    def predict(self, X_cat):
        """Return predicted diet class labels."""
        y_encoded = self.model.predict(X_cat)
        return self.encoder.inverse_transform(y_encoded)

    def predict_proba(self, X_cat):
        """Return class probabilities (order corresponds to encoder.classes_)."""
        return self.model.predict_proba(X_cat)

    def save(self, path):
        """Save model, encoder, and feature names to a joblib file."""
        joblib.dump((self.model, self.encoder, self.feature_names), path)

    def load(self, path):
        """Load a previously saved model."""
        self.model, self.encoder, self.feature_names = joblib.load(path)