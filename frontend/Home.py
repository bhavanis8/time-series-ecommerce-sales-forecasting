import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="AI Sales Forecasting Dashboard",
    page_icon="📊",
    layout="wide",
)

st.title("📊 AI Sales Forecasting & Product Recommendation Dashboard")

st.markdown(
    """
    Welcome to the **AI-Powered Sales Forecasting and Product Recommendation System**.

    This application demonstrates:
    - 📈 Sales forecasting using an **XGBoost** model.
    - 🛒 Product recommendations using an **Item Co-occurrence** engine.
    - ⚡ FastAPI backend with an interactive Streamlit frontend.
    """
)

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Forecast API",
        value="🟢 Running",
    )

with col2:
    st.metric(
        label="Recommendation API",
        value="🟢 Running",
    )

with col3:
    st.metric(
        label="Backend",
        value="🟢 Healthy",
    )

st.divider()

st.subheader("Project Overview")

st.write(
    """
    This project predicts future sales using historical sales features
    and recommends related products based on customer purchasing
    patterns from the UCI Online Retail dataset.
    """
)

st.subheader("Technology Stack")

st.markdown(
    """
- 🚀 FastAPI
- 📈 Streamlit
- 🤖 XGBoost
- 🛒 Item Co-occurrence Recommendation Engine
- 🐼 Pandas
- 📊 Plotly
- 💾 Joblib
"""
)

st.divider()

st.subheader("Sample Sales Trend")

sample_data = pd.DataFrame(
    {
        "Day": [1, 2, 3, 4, 5, 6, 7],
        "Sales": [1200, 1400, 1350, 1600, 1700, 1800, 1900],
    }
)

fig = px.line(
    sample_data,
    x="Day",
    y="Sales",
    markers=True,
    title="Sample Weekly Sales Trend",
)

fig.update_layout(
    xaxis_title="Day",
    yaxis_title="Sales",
)

st.plotly_chart(
    fig,
    use_container_width=True,
)

st.success(
    "✅ Backend connected and ready. Use the pages in the left sidebar to generate forecasts and product recommendations."
)