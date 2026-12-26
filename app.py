import streamlit as st
import pandas as pd
from datetime import datetime, date

st.set_page_config(
    page_title="Employee Management Dashboard",
    page_icon="*",
    layout='wide'
)
st.title("Employee Analytical Dashboard")


# load Datasets

def load_data():
    return pd.read_csv(
        "emp.csv",
        parse_dates=['joining_date'])

df  = load_data()

st.success(f"Data Loaded Successfully : {len(df):,} emlpoyee Records")

# creating sidebar 
st.sidebar.title("Emplyee Dashboard")

search = st.sidebar.text_input(
    "Search Employee by name"
)
