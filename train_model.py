import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import StandardScaler
from models.diet_classifier import DietClassifier
from models.calorie_predictor import CaloriePredictor
from models.risk_estimator import RiskEstimator
from utils.preprocessing import encode_categorical_features, scale_numerical_features

# ------------------------------
# 1. Load dataset
# ------------------------------
df = pd.read_csv('data/synthetic_user_data.csv')
print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# ------------------------------
# 2. Verify required columns exist
# ------------------------------
required_cat_cols = [
    'diet_pref_sweet', 'diet_pref_savory',
    'allergy_dairy', 'allergy_nuts', 'allergy_gluten',
    'restriction_vegan', 'restriction_keto', 'restriction_paleo',
    'restriction_mediterranean'
]
missing = [col for col in required_cat_cols if col not in df.columns]
if missing:
    raise ValueError(f"Missing columns in dataset: {missing}. Run the data generation script first.")

# ------------------------------
# 3. Train Diet Classifier (Naïve Bayes)
# ------------------------------
print("\n--- Training Diet Classifier ---")
X_cat = encode_categorical_features(df, required_cat_cols)   # No prefix argument needed!
y_diet = df['target_diet']

diet_clf = DietClassifier()
diet_clf.train(X_cat, y_diet)
diet_clf.save('models/diet_classifier.joblib')
print("✓ Diet classifier saved.")

# ------------------------------
# 4. Train Calorie Predictor (Polynomial Regression)
# ------------------------------
print("\n--- Training Calorie Predictor ---")
activity_map = {'sedentary':1, 'light':2, 'moderate':3, 'active':4, 'very active':5}
df['activity_encoded'] = df['activity'].map(activity_map)

X_num = df[['weight', 'age', 'height', 'activity_encoded']].copy()
X_num['bmi'] = df['bmi']
X_num['bmr'] = df['bmr']
y_cal = df['target_calories']

num_scaler = StandardScaler()
X_num_scaled = num_scaler.fit_transform(X_num)
joblib.dump(num_scaler, 'models/num_scaler.joblib')

calorie_reg = CaloriePredictor(degree=2)
calorie_reg.train(X_num_scaled, y_cal)
calorie_reg.save('models/calorie_predictor.joblib')
print("✓ Calorie predictor saved.")

# ------------------------------
# 5. Train Risk Estimator (Logistic Regression)
# ------------------------------
print("\n--- Training Risk Estimator ---")
risk_features = ['bmi', 'sugar_intake_g', 'sodium_intake_mg',
                 'family_history_diabetes', 'family_history_hypertension']
X_risk = df[risk_features].copy()

risk_scaler = StandardScaler()
X_risk[['bmi', 'sugar_intake_g', 'sodium_intake_mg']] = risk_scaler.fit_transform(
    X_risk[['bmi', 'sugar_intake_g', 'sodium_intake_mg']]
)
joblib.dump(risk_scaler, 'models/risk_scaler.joblib')

y_risk = df['target_risk']

risk_est = RiskEstimator(class_weight='balanced')
risk_est.train(X_risk, y_risk)
risk_est.save('models/risk_estimator.joblib')
print("✓ Risk estimator saved.")

print("\n✅ All models trained and saved successfully!")