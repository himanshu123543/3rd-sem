# Q6: Data cleaning (run this BEFORE q7, q9)
import pandas as pd
import numpy as np

df = pd.read_csv("student_data.csv")
subjects = ["Python", "Data_Visualization", "Mathematics", "Physics"]

print("Missing values (True/False):")
print(df.isnull().head())

print("\nMissing values in each column:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

# incorrect entries -> NaN
for c in subjects:
    df.loc[(df[c] < 0) | (df[c] > 100), c] = np.nan
df.loc[(df["Study_Hours"] < 0) | (df["Study_Hours"] > 24), "Study_Hours"] = np.nan
df.loc[(df["Attendance"] < 0) | (df["Attendance"] > 100), "Attendance"] = np.nan

# fill missing numerical values with median
num_cols = subjects + ["Study_Hours", "Attendance"]
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

print("\nMissing values after cleaning:", df.isnull().sum().sum())
df.to_csv("student_data_cleaned.csv", index=False)
print("Cleaned file saved as student_data_cleaned.csv")
