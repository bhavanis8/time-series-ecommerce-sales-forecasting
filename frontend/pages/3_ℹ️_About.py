import streamlit as st


st.title("ℹ️ About")

st.markdown(
    """
# AI-Powered Sales Forecasting & Product Recommendation System

This application combines **machine learning** and a **FastAPI backend**
to forecast sales and recommend products using the **UCI Online Retail**
dataset.

---

## ✨ Features

- 📈 Sales Forecasting using XGBoost
- 🛒 Product Recommendation using an Item Co-occurrence Model
- 🚀 FastAPI REST API
- 📊 Interactive Streamlit Dashboard
- 💾 Trained ML models with Joblib

---

## 🛠️ Technology Stack

- Python
- FastAPI
- Streamlit
- XGBoost
- Pandas
- Plotly
- Joblib

---

## 📂 Dataset

**UCI Online Retail Dataset**

The recommendation engine is trained on customer purchasing patterns,
while the forecasting model predicts future sales from engineered
historical sales features.

---

## 🎓 Developed As

Final Year Project
"""
)

st.success(
    "✅ Project migration completed successfully and ready for demonstration."
)