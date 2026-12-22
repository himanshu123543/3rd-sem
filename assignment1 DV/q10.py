# Q10: Case study - complete exploratory data visualization workflow
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

subjects = ["Python", "Data_Visualization", "Mathematics", "Physics"]

# 1. Load dataset
df = pd.read_csv("student_data.csv")

# 2. Inspect structure
print(df.info())
print(df.head())

# 3. Missing values
print("\nMissing values:")
print(df.isnull().sum())

# 4. Clean data
df = df.drop_duplicates()
for c in subjects:
    df.loc[(df[c] < 0) | (df[c] > 100), c] = np.nan
df.loc[(df["Study_Hours"] < 0) | (df["Study_Hours"] > 24), "Study_Hours"] = np.nan
df.loc[(df["Attendance"] < 0) | (df["Attendance"] > 100), "Attendance"] = np.nan
num = subjects + ["Study_Hours", "Attendance"]
df[num] = df[num].fillna(df[num].median())
df["Avg_Marks"] = df[subjects].mean(axis=1)

# 5. Descriptive statistics
print("\nDescriptive statistics:")
print(df[num + ["Avg_Marks"]].describe().round(2))

# 6. Visualizations
fig, ax = plt.subplots(2, 2, figsize=(14, 10))

# Plot 1: Scatter + trend line
ax[0, 0].scatter(df["Study_Hours"], df["Avg_Marks"], c=df["Attendance"], cmap="viridis")
slope, intercept = np.polyfit(df["Study_Hours"], df["Avg_Marks"], 1)
xs = np.linspace(df["Study_Hours"].min(), df["Study_Hours"].max(), 50)
ax[0, 0].plot(xs, slope * xs + intercept, "r--", label=f"Trend (slope={slope:.1f})")
ax[0, 0].set_title("Study Hours vs Average Marks (colour = attendance)")
ax[0, 0].set_xlabel("Study Hours")
ax[0, 0].set_ylabel("Average Marks")
ax[0, 0].legend()

# Plot 2: Histogram
ax[0, 1].hist(df["Avg_Marks"], bins=12, color="skyblue", edgecolor="black")
ax[0, 1].axvline(df["Avg_Marks"].mean(), color="red", linestyle="--", label="Mean")
ax[0, 1].set_title("Distribution of Average Marks")
ax[0, 1].set_xlabel("Average Marks")
ax[0, 1].set_ylabel("Students")
ax[0, 1].legend()

# Plot 3: Subject-wise bar chart
sub_mean = df[subjects].mean()
ax[1, 0].bar(sub_mean.index, sub_mean.values, color="seagreen")
ax[1, 0].set_title("Average Marks by Subject")
ax[1, 0].set_ylabel("Marks")
ax[1, 0].tick_params(axis="x", rotation=20)
ax[1, 0].annotate("Lowest", xy=(sub_mean.argmin(), sub_mean.min()),
                  xytext=(sub_mean.argmin(), sub_mean.min() + 8),
                  arrowprops=dict(arrowstyle="->"))

# Plot 4: Gender and Section comparison
gm = df.groupby("Gender")["Avg_Marks"].mean()
sm = df.groupby("Section")["Avg_Marks"].mean()
ax[1, 1].bar(["Male", "Female"], [gm["Male"], gm["Female"]], color=["#1f77b4", "#e377c2"], label="Gender")
ax[1, 1].bar(["Sec 22", "Sec 23"], [sm[22], sm[23]], color=["#ff7f0e", "#8c564b"], label="Section")
ax[1, 1].set_title("Average Marks: Gender and Section")
ax[1, 1].set_ylabel("Average Marks")
ax[1, 1].legend()

fig.suptitle("Student Performance - Exploratory Data Visualization", fontsize=16)
plt.tight_layout()
plt.savefig("q10_final_dashboard.png", dpi=300, bbox_inches="tight")
plt.show()

# Plot 5: Correlation heatmap
plt.figure(figsize=(7, 6))
corr = df[num + ["Avg_Marks"]].corr()
plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(label="Correlation")
plt.xticks(range(len(corr)), corr.columns, rotation=45, ha="right")
plt.yticks(range(len(corr)), corr.columns)
plt.title("Correlation Heatmap")
plt.savefig("q10_correlation.png", dpi=300, bbox_inches="tight")
plt.show()

# 7. Observations
print("\n--- Observations ---")
print("1. Study_Hours vs Avg_Marks correlation:", round(df["Study_Hours"].corr(df["Avg_Marks"]), 2))
print("2. Strongest subject:", sub_mean.idxmax(), "| Weakest subject:", sub_mean.idxmin())
print("3. Attendance vs Avg_Marks correlation:", round(df["Attendance"].corr(df["Avg_Marks"]), 2))
