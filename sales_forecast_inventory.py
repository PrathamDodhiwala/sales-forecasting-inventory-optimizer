import pandas as pd
from prophet import Prophet
import streamlit as st
from datetime import timedelta

st.title(" Sales Forecasting & Inventory Optimization")

uploaded_file = st.file_uploader("Upload your sales CSV file", type="csv")

if uploaded_file:
    data = pd.read_csv(uploaded_file)
    st.write("Raw Data:", data.head())

    product_list = data["Product"].unique()
    product_selected = st.selectbox("Select Product", product_list)

    df_product = data[data["Product"] == product_selected][["Date", "Sales"]]
    df_product = df_product.rename(columns={"Date": "ds", "Sales": "y"})
    df_product["ds"] = pd.to_datetime(df_product["ds"])

    periods = st.slider("Days to Forecast", 7, 90, 30)

    model = Prophet()
    model.fit(df_product)
    future = model.make_future_dataframe(periods=periods)
    forecast = model.predict(future)

    st.subheader("Forecasted Sales")
    st.line_chart(forecast[["ds", "yhat"]].set_index("ds"))

    st.subheader("Inventory Recommendation")
    avg_daily_sales = df_product["y"].mean()
    safety_stock_days = st.slider("Safety Stock Days", 1, 30, 7)
    reorder_point = avg_daily_sales * safety_stock_days
    st.write(f"Average Daily Sales: {avg_daily_sales:.2f}")
    st.write(f"Recommended Reorder Point: {reorder_point:.2f} units")
