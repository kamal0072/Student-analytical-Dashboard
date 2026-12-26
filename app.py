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
@st.cache_data(ttl=600)
def load_data():
    return pd.read_csv(
        "emp.csv",
        parse_dates=['joining_date'])

df = load_data()

st.success(f"Data Loaded Successfully : {len(df):,} emlpoyee Records")

# creating sidebar 
st.sidebar.title("Emplyee Dashboard")

search = st.sidebar.text_input(
    "Search Employee by name"
)

department = st.sidebar.multiselect(
    "Department",
    sorted(df['department'].unique()),
    default=sorted(df['department'].unique())
)

cities = st.sidebar.multiselect(
    "Cities",
    sorted(df['city'].unique()),
)


gender = st.sidebar.selectbox(
    "Gender",
    ["All" ]+ sorted(df['gender'].unique()),
)

status = st.sidebar.selectbox(
    "Employee Status",
    ["All" ] + sorted(df['status'].unique()),
)

min_salary  = df['salary'].min()
max_salary  = df['salary'].max()

salary_range = st.sidebar.slider(
    "Select Salary Range ",
    min_salary, max_salary,
    (min_salary, max_salary), step=1000
)


age_range = st.sidebar.slider(
    "Age Range", 
    df['age'].min(),
    df['age'].max(), step=5
)

start_date = st.sidebar.date_input(
    "joining date From",
    value=date(2015, 1, 1)
)

end_date = st.sidebar.date_input(
    "joining date To",
    value=date(2026, 12, 31)
)


show_active = st.sidebar.toggle(
    "Only high Performers"
)


filter_df = df.copy()

# apply Filters
if search:
    filter_df = filter_df[
        filter_df['name'].str.contains(search, case=False, na=False)
    ]


filter_df = filter_df[filter_df['department'].isin(department)]
filter_df = filter_df[filter_df['city'].isin(cities)]


if gender != "All":
    filter_df = filter_df[filter_df['gender'] == gender]
    # st.dataframe(filter_df)

if status != "All":
    filter_df = filter_df[filter_df['status'].str.lower() == status.lower() ]
    st.dataframe(filter_df)



