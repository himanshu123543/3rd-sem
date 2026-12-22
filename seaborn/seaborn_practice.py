import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    'Student': ['Amit', 'Rahul', 'Priya', 'Neha', 'Karan'],

    'Age': [19, 20, 19, 21, 20],

    'Marks': [80, 75, 90, 85, 70]
}

df = pd.DataFrame(data)

print(df)