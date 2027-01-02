import streamlit as st
import pandas as pd
from datetime import datetime, date
import plotly.express as px

st.set_page_config(
    page_title="Employee Management Dashboard", page_icon="*", layout="wide"
)
st.title("Employee Analytical Dashboard")


# load Datasets
@st.cache_data(ttl=600)
def load_data():
    return pd.read_csv("emp.csv", parse_dates=["joining_date"])


df = load_data()

st.success(f"Data Loaded Successfully : {len(df):,} emlpoyee Records")

# creating sidebar
st.sidebar.title("Emplyee Dashboard")

search = st.sidebar.text_input("Search Employee by name")

department = st.sidebar.multiselect(
    "Department",
    sorted(df["department"].unique()),
    default=sorted(df["department"].unique()),
)

cities = st.sidebar.multiselect(
    "Cities",
    sorted(df["city"].unique()),
)


gender = st.sidebar.selectbox(
    "Gender",
    ["All"] + sorted(df["gender"].unique()),
)

status = st.sidebar.selectbox(
    "Employee Status",
    ["All"] + sorted(df["status"].unique()),
)

min_salary = df["salary"].min()
max_salary = df["salary"].max()

salary_range = st.sidebar.slider(
    "Select Salary Range ", min_salary, max_salary, (min_salary, max_salary), step=1000
)


age_range = st.sidebar.slider("Age Range", df["age"].min(), df["age"].max(), (21, 60))
# print(age_range)


start_date = st.sidebar.date_input("joining date From", value=date(2015, 1, 1))

end_date = st.sidebar.date_input("joining date To", value=date(2026, 12, 31))


show_active = st.sidebar.toggle("Only high Performers")


filter_df = df.copy()

# apply Filters
if search:
    filter_df = filter_df[filter_df["name"].str.contains(search, case=False, na=False)]


filter_df = filter_df[filter_df["department"].isin(department)]
filter_df = filter_df[filter_df["city"].isin(cities)]


if gender != "All":
    filter_df = filter_df[filter_df["gender"] == gender]
    # st.dataframe(filter_df)

if status != "All":
    filter_df = filter_df[filter_df["status"].str.lower() == status.lower()]
    # st.dataframe(filter_df)

filter_df = filter_df[filter_df["salary"].between(salary_range[0], salary_range[1])]

filter_df = filter_df[filter_df["age"].between(age_range[0], age_range[1])]


# date filter
filter_df = filter_df[
    (filter_df["joining_date"].dt.date >= start_date)
    & (filter_df["joining_date"].dt.date <= end_date)
]

if show_active:
    filter_df = filter_df[filter_df["performance"] >= 4]

st.subheader(f"showing  {len(filter_df)} of {len(df)} employees ..")


if filter_df.empty:
    st.warning("No Employees match the selected filteres")
else:
    st.dataframe(filter_df, width="content")


# KPI Cards
col1, col2, col3, col4 = st.columns(4, border=True)
with col1:
    st.metric("Total Employees", f"{len(filter_df):,}")

with col2:
    st.metric(
        "Average Salary",
        f"{filter_df['salary'].mean():,.2f}" if len(filter_df) else "0",
    )


with col3:
    st.metric(
        "Average Age", f"{filter_df['age'].mean():,.2f}" if len(filter_df) else "0"
    )


with col4:
    st.metric("High Performers", f"{(filter_df['performance'] >= 4).sum():,}")


# charts
if not filter_df.empty:
    col1, col2 = st.columns(2)

    with col1:
        department_charts = filter_df["department"].value_counts().reset_index()
        department_charts.columns = ["department", "No_of_employees"]
        # st.dataframe(department_charts)

        fig = px.bar(department_charts, x="department", y="No_of_employees")

        st.plotly_chart(fig, width="stretch")

    with col2:
        fig = px.histogram(filter_df, x="salary", title="Salary Distribution")
        st.plotly_chart(fig, width="stretch")


# Data tables
st.subheader("Employee Records..")
st.write(f"Showing {len(filter_df):,} Matching Records")


st.dataframe(filter_df, height=500, width="stretch", hide_index=True, lazy=True)


# Download filter_df
csv_data = filter_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Your analysed Data..",
    data=csv_data,
    file_name="employee_data.csv",
    mime="text/csv",
)

# Employee Editor
st.subheader("Edit Employee Records")

editable_df = filter_df.head(100).copy()

edited_df = st.data_editor(
    editable_df, num_rows="fixed", disabled=["employee_id"], width="stretch"
)

if st.button("Save edited records"):
    st.write("Edited records:")
    st.dataframe(edited_df)

else:
    if filter_df.empty:
        st.warning("No employee records found.")


col1, col2 = st.columns(2)
