import streamlit as st

from utils.api import forecast


st.title("📈 Sales Forecast")

st.write(
    """
    Enter the historical sales features below to generate
    a sales prediction using the trained XGBoost model.
    """
)

lag_1 = st.number_input(
    "Lag 1 (Previous Day Sales)",
    value=1500.0,
)

lag_7 = st.number_input(
    "Lag 7 (Sales Seven Days Ago)",
    value=1450.0,
)

rolling_mean_7 = st.number_input(
    "7-Day Rolling Mean",
    value=1480.0,
)

rolling_std_7 = st.number_input(
    "7-Day Rolling Standard Deviation",
    value=120.0,
)

month = st.number_input(
    "Month",
    min_value=1,
    max_value=12,
    value=7,
)

day = st.number_input(
    "Day",
    min_value=1,
    max_value=31,
    value=7,
)

weekday = st.number_input(
    "Weekday (0 = Monday, 6 = Sunday)",
    min_value=0,
    max_value=6,
    value=1,
)

if st.button("🚀 Predict Sales", use_container_width=True):

    request = {
        "lag_1": lag_1,
        "lag_7": lag_7,
        "rolling_mean_7": rolling_mean_7,
        "rolling_std_7": rolling_std_7,
        "month": month,
        "day": day,
        "weekday": weekday,
    }

    try:
        response = forecast(request)

        st.success(
            f"📈 Predicted Sales: {response['predicted_sales']:.2f}"
        )

        st.info(
            f"Model Used: {response['model']}"
        )

    except Exception as error:
        st.error(
            f"Failed to generate forecast.\n\n{error}"
        )