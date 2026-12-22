# Q7: NumPy analysis (needs student_data_cleaned.csv from q6.py)
import numpy as np
import pandas as pd

df = pd.read_csv("student_data_cleaned.csv").head(10)
arr = df[["Python", "Data_Visualization", "Mathematics"]].to_numpy()   # 10 x 3

print("Marks array:")
print(arr)
print("\nSubject-wise average:", arr.mean(axis=0))
print("Student-wise total:", arr.sum(axis=1))
print("Highest marks:", arr.max())
print("Lowest marks:", arr.min())
print("Standard deviation:", round(arr.std(), 2))

student_avg = arr.mean(axis=1)
print("\nStudent averages:", student_avg.round(2))
print("Roll numbers with average > 75:", df["Roll_No"].to_numpy()[student_avg > 75])
