import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    conn = mysql.connector.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', ''),
        database=os.getenv('DB_DATABASE', 'smart_diet'),
        port=int(os.getenv('DB_PORT', 3306))
    )
    return conn

def insert_user(data):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO users (
            age, weight, height, gender, activity,
            diet_pref_sweet, diet_pref_savory,
            allergy_dairy, allergy_nuts, allergy_gluten,
            restriction_vegan, restriction_keto, restriction_paleo, restriction_mediterranean,
            sugar_intake_g, sodium_intake_mg,
            family_history_diabetes, family_history_hypertension
        ) VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s,
            %s, %s, %s, %s
        )
    """
    values = (
        data['age'], data['weight'], data['height'], data['gender'], data['activity'],
        data['diet_pref_sweet'], data['diet_pref_savory'],
        data['allergy_dairy'], data['allergy_nuts'], data['allergy_gluten'],
        data['restriction_vegan'], data['restriction_keto'], data['restriction_paleo'], data['restriction_mediterranean'],
        data['sugar_intake_g'], data['sodium_intake_mg'],
        data['family_history_diabetes'], data['family_history_hypertension']
    )
    cursor.execute(query, values)
    conn.commit()
    user_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return user_id

def insert_recommendation(user_id, diet, calories, risk_prob):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO recommendations (user_id, recommended_diet, daily_calories, risk_probability)
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (user_id, diet, calories, risk_prob))
    conn.commit()
    cursor.close()
    conn.close()

def insert_weight_log(user_id, weight):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "INSERT INTO weight_logs (user_id, weight) VALUES (%s, %s)"
    cursor.execute(query, (user_id, weight))
    conn.commit()
    cursor.close()
    conn.close()