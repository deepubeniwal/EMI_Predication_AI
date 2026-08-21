# 💳 EMIPredict AI

An AI-powered Machine Learning system that predicts **EMI Eligibility** and **Maximum Monthly EMI** using customer financial and demographic information.

## 📌 Project Overview

EMIPredict AI helps financial institutions assess loan applicants by:

- Predicting EMI Eligibility (Eligible / High Risk / Not Eligible)
- Predicting Maximum Affordable Monthly EMI
- Comparing multiple ML models
- Tracking experiments using MLflow
- Providing a real-time prediction web application using Streamlit

---

## 🚀 Features

- Data Preprocessing & Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- 3 Classification Models
- 3 Regression Models
- MLflow Experiment Tracking
- Streamlit Multi-page Web Application

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Seaborn
- MLflow
- Streamlit

---

## 🤖 Machine Learning Models

### Classification

| Model | Accuracy |
|--------|----------|
| Logistic Regression | 89.19% |
| Random Forest | 93.73% |
| **XGBoost** | **96.79%** |

### Regression

| Model | R² Score |
|--------|-----------|
| Linear Regression | 0.7079 |
| Random Forest | 0.9582 |
| **XGBoost** | **0.9843** |

---

## 📂 Project Structure

EMI_Predict_AI/
│
├── data/
├── models/
├── notebook/
├── streamlit_app/
├── mlflow.db
├── mlruns/
├── requirements.txt
└── README.md

---

## ▶️ Run the Streamlit App

```bash
cd streamlit_app
streamlit run app.py
```

---

## 📊 Best Models

- **Classification:** XGBoost (96.79%)
- **Regression:** XGBoost Regressor (R² = 0.9843)

---

## 👨‍💻 Developed By
**Pradeep**

Labmentix Machine Learning Internship Project