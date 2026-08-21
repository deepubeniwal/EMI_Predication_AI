import streamlit as st

st.set_page_config(
    page_title="EMIPredict AI",
    page_icon="💳",
    layout="wide"
)

st.title("💳 EMIPredict AI")
st.subheader("AI-Powered EMI Eligibility & EMI Prediction System")

st.markdown("---")

st.markdown("""
### Project Overview

This application predicts:

- ✅ EMI Eligibility (Classification)
- ✅ Maximum Monthly EMI (Regression)

**Best Models Used**

- Classification → XGBoost (96.79% Accuracy)
- Regression → XGBoost Regressor (R² = 0.9843)

Use the left sidebar to navigate between pages.
""")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.metric("Classification Accuracy", "96.79%")

with col2:
    st.metric("Regression R² Score", "0.9843")

st.success("Project developed using Python, XGBoost, MLflow and Streamlit.")