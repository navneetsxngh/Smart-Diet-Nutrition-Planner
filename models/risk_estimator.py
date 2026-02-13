import joblib
from sklearn.linear_model import LogisticRegression

class RiskEstimator:
    """
    Logistic regression classifier for health risk assessment.
    Predicts probability of being at high risk for hypertension/diabetes.
    """
    def __init__(self, **kwargs):
        # Use class_weight='balanced' if you have imbalanced data
        self.model = LogisticRegression(max_iter=1000, **kwargs)

    def train(self, X, y):
        """X : feature matrix (scaled continuous + binary), y : binary target."""
        self.model.fit(X, y)

    def predict_proba(self, X):
        """Return probability of class 1 (high risk)."""
        return self.model.predict_proba(X)[:, 1]

    def predict(self, X):
        """Return binary predictions (0/1)."""
        return self.model.predict(X)

    def save(self, path):
        joblib.dump(self.model, path)

    def load(self, path):
        self.model = joblib.load(path)