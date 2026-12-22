# Q5: Basic EDA using Pandas
import pandas as pd

df = pd.read_csv("student_data.csv")
subjects = ["Python", "Data_Visualization", "Mathematics", "Physics"]

print("First 10 records:")
print(df.head(10))

print("\nNumber of rows:", df.shape[0])
print("Number of columns:", df.shape[1])

print("\nColumn names:")
print(list(df.columns))

print("\nData types:")
print(df.dtypes)

print("\nDescriptive statistics:")
print(df.describe())

print("\nAverage marks of each subject:")
print(df[subjects].mean().round(2))
