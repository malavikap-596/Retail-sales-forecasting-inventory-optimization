import streamlit as st
import pandas as pd

st.title("Retail Sales Forecast Dashboard")

# Load forecast
df = pd.read_csv("../outputs/forecasts.csv")

st.subheader("Forecasted Sales")
st.line_chart(df['forecast'])

# Load inventory
inv = pd.read_csv("../outputs/inventory_report.csv")

st.subheader("Inventory Insights")
st.write(inv)