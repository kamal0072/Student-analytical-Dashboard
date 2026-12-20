import streamlit as st
import pandas as pd
import numpy  as np

np.random.seed(42)

# generating Random Data
TOTAL_RECORDS  = 500_000

dept = [
    "IT", "HR", "Finance", "Sales", "Operation", "Marketing", "CA"
]
CITIES = [
    "Delhi", 'Mumbai', "Pune", "Noida", "Lucknow", "Chennai", "Banglore"
]

GENDERS = ["Male", "Female", "Others"]

STATUSES = ["Active", "InActive"]

df = pd.DataFrame({
    "employee_id" : np.arange(1, TOTAL_RECORDS+1),
    "name" : [f"Employee_{i}" for i in range(1, TOTAL_RECORDS+1)],
    "age" : np.random.randint(21, 61, TOTAL_RECORDS),
    'gender' : np.random.choice(GENDERS, TOTAL_RECORDS),
    "department" : np.random.choice(dept, TOTAL_RECORDS),
    "city" : np.random.choice(CITIES, TOTAL_RECORDS),
    "salary" : np.random.randint(25000, 50000, TOTAL_RECORDS),
    "status" : np.random.choice(STATUSES, TOTAL_RECORDS),
    "joining_date" : pd.to_datetime(
        np.random.choice(
            pd.date_range("2015-01-01", "2026-12-31"), TOTAL_RECORDS
        )
    ),
    "performance" : np.random.randint(
        1, 6, TOTAL_RECORDS
    )
})

df.to_csv("emp.csv", index=False)
print("Data set Created...")
print(df.head(10))
print(len(df))

print("Hello world")
