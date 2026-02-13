CREATE DATABASE smart_diet;
USE smart_diet;

-- Users table (stores once per user; in a real app you'd have user accounts)
CREATE TABLE users (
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

-- Recommendations table (linked to user)
CREATE TABLE recommendations (
    rec_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    recommended_diet VARCHAR(50),
    daily_calories INT,
    risk_probability FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Weight logs for feedback loop
CREATE TABLE weight_logs (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    weight FLOAT,
    logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);