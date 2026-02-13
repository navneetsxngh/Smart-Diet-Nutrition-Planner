# 🥗 Smart Diet & Nutrition Planner

A complete **health‑tech web application** that acts as a digital nutritionist.  
Users enter their biometrics, dietary preferences, and health markers; the system uses machine learning to recommend a personalised diet, estimate daily calorie needs, and assess health risks.  
All data is stored in a MySQL database, and a feedback loop allows users to log daily weight for continuous improvement.

---

## ✨ Features

- **Personalised Diet Classification** – Naïve Bayes classifier predicts the most suitable diet (Keto, Paleo, Mediterranean, Vegan, Low‑Sodium, Low‑Glycemic, or Standard).
- **Calorie & Macro Prediction** – Polynomial regression estimates daily calorie requirements based on BMR, TDEE, and weight goals.
- **Health Risk Assessment** – Logistic regression gives a probability of being at high risk for hypertension or Type 2 Diabetes.
- **Risk‑Aware Recommendations** – If a high risk is detected, the system automatically adjusts the diet suggestion toward safer options (e.g., Low‑Sodium).
- **Database Persistence** – All user inputs and recommendations are stored in MySQL.
- **Feedback Loop** – Users can log their weight daily; this data can later be used to retrain the calorie prediction model.

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Database**: MySQL (via `mysql-connector-python`)
- **Machine Learning**: scikit‑learn (Naïve Bayes, Linear/Polynomial Regression, Logistic Regression)
- **Data Processing**: pandas, numpy
- **Model Persistence**: joblib
- **Frontend**: HTML, CSS (simple templates)

---

## 📁 Project Structure

```
smart-diet-planner/
│
├── app.py                     # Main Flask application
├── config.py                  # Configuration (DB credentials, settings)
├── database.py                # MySQL connection & CRUD operations
├── verify_database.py         # Checks database & tables
├── setup_database.py          # Auto-create database & tables
├── train_models.py            # Train ML models
├── requirements.txt           # Python dependencies
├── schema.sql                 # MySQL schema
│
├── models/                    # ML model code & saved artifacts
│   ├── diet_classifier.py
│   ├── calorie_predictor.py
│   ├── risk_estimator.py
│   ├── model_utils.py
│   ├── diet_classifier.joblib
│   ├── calorie_predictor.joblib
│   ├── risk_estimator.joblib
│   ├── num_scaler.joblib
│   └── risk_scaler.joblib
│
├── data/
│   └── generate_synthetic_data.py   # Synthetic dataset generation
│
├── utils/
│   └── preprocessing.py             # Encoding & scaling helpers
│
├── templates/                       # Flask HTML templates
│   ├── index.html
│   ├── result.html
│   └── feedback.html
│
└── static/
    └── style.css                    # CSS styling
```




## 📋 Prerequisites

- Python 3.8+
- MySQL Server (running locally or remotely)
- pip (Python package manager)

---

## 🔧 Installation

1. **Clone the repository**
```bash
git clone https://github.com/navneetsxngh/smart-diet-planner.git
cd smart-diet-planner
```

2. **Create and activate a virtual environment (recommended)**
```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
```

3. **Install dependencies**
```bash
   pip install -r requirements.txt
```

## 🗄️ Database Setup
1. Start your MySQL server and ensure you have a user with sufficient privileges.
2. Create the database and tables automatically:
```bash
python setup_database.py
```
(Edit the credentials in the script or in config.py first.)

Alternatively, run the provided SQL script manually:
```bash
python verify_database.py
```

3. Verify the setup:
```bash
python verify_database.py
```
You should see a success message for the database and all three tables.

## 📊 Data Generation & Model Training
The project uses synthetic data to train the models, so you don’t need real user data initially.

1. Generate synthetic user data (5000 records):
```bash
python data/generate_synthetic_data.py
```
This creates data/synthetic_user_data.csv.

2. Train all models:
```bash
python train_models.py
```
The trained models and scalers will be saved inside the models/ folder.

## 🚀 Running the Application
1. Start the Flask development server:
```bash
python app.py
```

2. Open your browser and go to http://127.0.0.1:5000.
3. Fill out the form and click Get My Diet Plan.


## 📱 Usage Guide
**➤ Home Page (/)**
- Enter your age, weight, height, gender, and activity level.
- Select dietary preferences, allergies, and restrictions (checkboxes).
- Provide sugar intake, sodium intake, and family health history.
- Submit the form.

**➤ Recommendation Page (/result)**
- Displays your recommended diet, daily calorie target, and health risk probability.
- If the risk is high, you’ll see a warning and the diet probabilities are adjusted toward safer options.
- The page also shows the adjusted probabilities for each diet class.
- A link allows you to log your weight for the feedback loop.

**➤ Weight Logging (/feedback)**
- Enter your user_id (shown on the result page) and your current weight.
- This record is stored in the weight_logs table for future model improvements.


## 🌐 API Endpoints
| Endpoint     | Method | Description                                                                                                         |
| ------------ | ------ | ------------------------------------------------------------------------------------------------------------------- |
| `/`          | `GET`  | Renders the main input form for user details.                                                                       |
| `/recommend` | `POST` | Processes submitted form data, stores user information in the database, and returns diet & calorie recommendations. |
| `/feedback`  | `GET`  | Displays the feedback form for weight updates.                                                                      |
| `/feedback`  | `POST` | Logs user weight feedback into the database.                                                                        |


## 🧠 Model Details
- **Diet Classification** – Categorical Naïve Bayes with Laplace smoothing. Inputs: one‑hot encoded preferences/allergies/restrictions.

- **Calorie Prediction** – Polynomial regression (degree 2) on features: weight, age, height, activity (encoded), BMI, BMR.

- **Health Risk** – Logistic regression on BMI, sugar intake, sodium intake, and family history flags.

Risk probability is used to reweight diet class probabilities when above a threshold (0.6).

## 📄 License

This project is open source and available under the MIT License.


## 🙏 Acknowledgements
- Inspired by the Smart Diet & Nutrition Planner PDF.

- Built with Python, Flask, scikit‑learn, and MySQL.

- Synthetic data logic based on common nutritional guidelines.
