import joblib
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

class CaloriePredictor:
    """
    Linear or polynomial regression model for predicting daily calorie needs.
    Uses PolynomialFeatures to capture non‑linear relationships.
    """
    def __init__(self, degree=1):
        self.degree = degree
        self.poly = PolynomialFeatures(degree=degree, include_bias=False)
        self.model = LinearRegression()

    def train(self, X_num, y):
        """
        X_num : numpy array or DataFrame of numerical features (already scaled).
        y     : target calorie values.
        """
        X_poly = self.poly.fit_transform(X_num)
        self.model.fit(X_poly, y)

    def predict(self, X_num):
        """
        X_num : numerical features (must be same scaling as training data).
        """
        X_poly = self.poly.transform(X_num)
        return self.model.predict(X_poly)

    def save(self, path):
        """Save model, polynomial transformer, and degree."""
        joblib.dump((self.model, self.poly, self.degree), path)

    def load(self, path):
        """Load a previously saved model."""
        self.model, self.poly, self.degree = joblib.load(path)