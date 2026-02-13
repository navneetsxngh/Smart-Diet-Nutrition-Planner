#!/usr/bin/env python3
"""
Smart Diet Planner – Database Setup Script.
Creates the database and all required tables automatically.
Uses .env file for credentials.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Load .env
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

# ------------------------------
# 1. Database configuration
# ------------------------------
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_NAME = os.getenv('DB_DATABASE', 'smart_diet')
DB_PORT = int(os.getenv('DB_PORT', 3306))

# ------------------------------
# 2. Schema definition
# ------------------------------
CREATE_DB_QUERY = f"CREATE DATABASE IF NOT EXISTS {DB_NAME}"

CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    age INT,
    weight FLOAT,
    height FLOAT,
    gender ENUM('Male','Female'),
    activity ENUM('sedentary','light','moderate','active','very active'),
    diet_pref_sweet BOOLEAN,
    diet_pref_savory BOOLEAN,
    allergy_dairy BOOLEAN,
    allergy_nuts BOOLEAN,
    allergy_gluten BOOLEAN,
    restriction_vegan BOOLEAN,
    restriction_keto BOOLEAN,
    restriction_paleo BOOLEAN,
    restriction_mediterranean BOOLEAN,
    sugar_intake_g FLOAT,
    sodium_intake_mg FLOAT,
    family_history_diabetes BOOLEAN,
    family_history_hypertension BOOLEAN,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""

CREATE_RECOMMENDATIONS_TABLE = """
CREATE TABLE IF NOT EXISTS recommendations (
    rec_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    recommended_diet VARCHAR(50),
    daily_calories INT,
    risk_probability FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
"""

CREATE_WEIGHT_LOGS_TABLE = """
CREATE TABLE IF NOT EXISTS weight_logs (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    weight FLOAT,
    logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
"""

# ------------------------------
# 3. Execute setup
# ------------------------------
def setup_database():
    try:
        # Connect without database
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        )
        cursor = conn.cursor()

        # Create database if not exists
        cursor.execute(CREATE_DB_QUERY)
        print(f"✅ Database '{DB_NAME}' ready (created if missing).")

        # Use the database
        cursor.execute(f"USE {DB_NAME}")

        # Create tables
        cursor.execute(CREATE_USERS_TABLE)
        print("✅ Table 'users' ready.")

        cursor.execute(CREATE_RECOMMENDATIONS_TABLE)
        print("✅ Table 'recommendations' ready.")

        cursor.execute(CREATE_WEIGHT_LOGS_TABLE)
        print("✅ Table 'weight_logs' ready.")

        conn.commit()
        cursor.close()
        conn.close()
        print("\n🎉 Database setup completed successfully!")

    except Error as e:
        print(f"❌ Error: {e}")
        return

if __name__ == "__main__":
    setup_database()