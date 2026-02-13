from flask import Flask, render_template, request, redirect, url_for, session
import pandas as pd
import numpy as np
import joblib
from dotenv import load_dotenv
import os

from models.diet_classifier import DietClassifier
from models.calorie_predictor import CaloriePredictor
from models.risk_estimator import RiskEstimator
from database import insert_user, insert_recommendation, insert_weight_log
from utils.preprocessing import encode_categorical_features

load_dotenv()   # Load .env variables

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Optionally, you can still use a Config class, but env is already loaded.

# ---------- Load trained models and scalers ----------
diet_clf = DietClassifier()
diet_clf.load('models/diet_classifier.joblib')

calorie_reg = CaloriePredictor()
calorie_reg.load('models/calorie_predictor.joblib')

risk_est = RiskEstimator()
risk_est.load('models/risk_estimator.joblib')

num_scaler = joblib.load('models/num_scaler.joblib')
risk_scaler = joblib.load('models/risk_scaler.joblib')

# Activity mapping
activity_map = {'sedentary':1, 'light':2, 'moderate':3, 'active':4, 'very active':5}
RISK_THRESHOLD = 0.6

# ---------- Routes ----------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    # 1. Collect form data
    user_data = {
        'age': int(request.form['age']),
        'weight': float(request.form['weight']),
        'height': float(request.form['height']),
        'gender': request.form['gender'],
        'activity': request.form['activity'],
        'diet_pref_sweet': int('diet_pref_sweet' in request.form),
        'diet_pref_savory': int('diet_pref_savory' in request.form),
        'allergy_dairy': int('allergy_dairy' in request.form),
        'allergy_nuts': int('allergy_nuts' in request.form),
        'allergy_gluten': int('allergy_gluten' in request.form),
        'restriction_vegan': int('restriction_vegan' in request.form),
        'restriction_keto': int('restriction_keto' in request.form),
        'restriction_paleo': int('restriction_paleo' in request.form),
        'restriction_mediterranean': int('restriction_mediterranean' in request.form),
        'sugar_intake_g': float(request.form['sugar_intake_g']),
        'sodium_intake_mg': float(request.form['sodium_intake_mg']),
        'family_history_diabetes': int('family_history_diabetes' in request.form),
        'family_history_hypertension': int('family_history_hypertension' in request.form)
    }

    # 2. Store user in database
    user_id = insert_user(user_data)

    # 3. Prepare features for models
    # ---- Categorical for diet classifier ----
    cat_df = pd.DataFrame([user_data])
    cat_cols = ['diet_pref_sweet','diet_pref_savory','allergy_dairy','allergy_nuts',
                'allergy_gluten','restriction_vegan','restriction_keto',
                'restriction_paleo','restriction_mediterranean']
    X_cat = encode_categorical_features(cat_df, cat_cols)
    # Align columns with training
    for col in diet_clf.feature_names:
        if col not in X_cat.columns:
            X_cat[col] = 0
    X_cat = X_cat[diet_clf.feature_names]

    # ---- Numerical for calorie predictor ----
    bmi_val = user_data['weight'] / ((user_data['height']/100)**2)
    bmr_val = 10*user_data['weight'] + 6.25*user_data['height'] - 5*user_data['age']
    if user_data['gender'] == 'Male':
        bmr_val += 5
    else:
        bmr_val -= 161

    num_df = pd.DataFrame([{
        'weight': user_data['weight'],
        'age': user_data['age'],
        'height': user_data['height'],
        'activity_encoded': activity_map[user_data['activity']],
        'bmi': bmi_val,
        'bmr': bmr_val
    }])
    X_num_scaled = num_scaler.transform(num_df)

    # ---- Risk features ----
    risk_df = pd.DataFrame([{
        'bmi': bmi_val,
        'sugar_intake_g': user_data['sugar_intake_g'],
        'sodium_intake_mg': user_data['sodium_intake_mg'],
        'family_history_diabetes': user_data['family_history_diabetes'],
        'family_history_hypertension': user_data['family_history_hypertension']
    }])
    # Scale continuous risk features
    risk_df[['bmi','sugar_intake_g','sodium_intake_mg']] = risk_scaler.transform(
        risk_df[['bmi','sugar_intake_g','sodium_intake_mg']]
    )

    # 4. Predictions
    # Risk probability
    risk_prob = risk_est.predict_proba(risk_df)[0]

    # Diet probabilities (original)
    diet_probs = diet_clf.predict_proba(X_cat)[0]
    diet_classes = diet_clf.encoder.classes_

    # Adjust probabilities based on risk
    adjusted_probs = diet_probs.copy()
    if risk_prob > RISK_THRESHOLD:
        for i, diet in enumerate(diet_classes):
            if diet in ['Keto', 'Paleo']:
                adjusted_probs[i] *= 0.1
            elif diet in ['Low-Sodium', 'Low-Glycemic']:
                adjusted_probs[i] *= 1.5
        adjusted_probs /= adjusted_probs.sum()

    recommended_diet = diet_classes[np.argmax(adjusted_probs)]

    # Calorie prediction
    calories = calorie_reg.predict(X_num_scaled)[0]

    # 5. Store recommendation in database
    insert_recommendation(user_id, recommended_diet, int(round(calories)), float(risk_prob))

    # 6. Render result page
    return render_template('result.html',
                           user_id=user_id,
                           diet=recommended_diet,
                           calories=int(round(calories)),
                           risk_prob=round(risk_prob, 3),
                           high_risk=risk_prob > RISK_THRESHOLD,
                           diet_probs=dict(zip(diet_classes, adjusted_probs)))

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        user_id = int(request.form['user_id'])
        weight = float(request.form['weight'])
        insert_weight_log(user_id, weight)
        return render_template('feedback.html', message="Weight logged successfully!")
    return render_template('feedback.html', message=None)

if __name__ == '__main__':
    app.run(debug=True)