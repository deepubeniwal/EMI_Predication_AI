import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Model Performance",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Model Performance Dashboard")
st.markdown("Performance comparison of Classification and Regression models.")

# -----------------------------
# Classification Results
# -----------------------------

st.header("Classification Models")

classification = pd.DataFrame({
    "Model": [
        "Logistic Regression",
        "Random Forest",
        "XGBoost"
    ],
    "Accuracy": [0.8919, 0.9373, 0.9679],
    "Precision": [0.8581, 0.9399, 0.9646],
    "Recall": [0.8919, 0.9373, 0.9679],
    "F1 Score": [0.8721, 0.9166, 0.9638]
})

st.dataframe(
    classification.style.highlight_max(
        subset=["Accuracy","Precision","Recall","F1 Score"],
        color="#90EE90"
    ),
    use_container_width=True
)

st.subheader("Accuracy Comparison")

st.bar_chart(
    classification.set_index("Model")["Accuracy"]
)

# -----------------------------
# Regression Results
# -----------------------------

st.header("Regression Models")

regression = pd.DataFrame({
    "Model": [
        "Linear Regression",
        "Random Forest",
        "XGBoost"
    ],
    "MAE": [2988.82, 936.83, 570.12],
    "RMSE": [4152.73, 1571.59, 962.78],
    "R² Score": [0.7079, 0.9582, 0.9843]
})

st.dataframe(
    regression.style.highlight_max(
        subset=["R² Score"],
        color="#90EE90"
    ).highlight_min(
        subset=["MAE","RMSE"],
        color="#90EE90"
    ),
    use_container_width=True
)

st.subheader("R² Score Comparison")

st.bar_chart(
    regression.set_index("Model")["R² Score"]
)

# -----------------------------
# Best Models
# -----------------------------

st.header("🏆 Best Performing Models")

col1, col2 = st.columns(2)

with col1:
    st.success("Best Classification Model")
    st.metric(
        "XGBoost Accuracy",
        "96.79%"
    )

with col2:
    st.success("Best Regression Model")
    st.metric(
        "XGBoost R²",
        "0.9843"
    )

st.markdown("---")

st.info("""
**Conclusion**

- XGBoost achieved the highest classification accuracy (96.79%).
- XGBoost Regressor achieved the best regression performance (R² = 0.9843).
- These models are selected for deployment in the EMI Prediction System.
""")