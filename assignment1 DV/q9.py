# Q9: Three subplots in one figure (needs student_data_cleaned.csv from q6.py)
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_data_cleaned.csv")
subjects = ["Python", "Data_Visualization", "Mathematics", "Physics"]
df["Avg_Marks"] = df[subjects].mean(axis=1)

fig, ax = plt.subplots(1, 3, figsize=(18, 5))

# 1. Scatter plot
ax[0].scatter(df["Study_Hours"], df["Avg_Marks"], c="blue", marker="o", alpha=0.7, label="Student")
ax[0].set_title("Study Hours vs Marks")
ax[0].set_xlabel("Study Hours per day")
ax[0].set_ylabel("Average Marks")
top = df.loc[df["Avg_Marks"].idxmax()]
ax[0].annotate("Topper", xy=(top["Study_Hours"], top["Avg_Marks"]),
               xytext=(top["Study_Hours"] - 3, top["Avg_Marks"] - 8),
               arrowprops=dict(arrowstyle="->", color="red"))
ax[0].legend()
ax[0].grid(True, alpha=0.5)

# 2. Histogram
ax[1].hist(df["Avg_Marks"], bins=10, color="orange", edgecolor="black", label="Students")
ax[1].axvline(df["Avg_Marks"].mean(), color="red", linestyle="--", label="Mean")
ax[1].set_title("Distribution of Marks")
ax[1].set_xlabel("Average Marks")
ax[1].set_ylabel("Number of Students")
ax[1].legend()

# 3. Bar chart
means = df[subjects].mean()
bars = ax[2].bar(means.index, means.values,
                 color=["#1f77b4", "#2ca02c", "#d62728", "#9467bd"], label="Average marks")
ax[2].set_title("Average Marks by Subject")
ax[2].set_xlabel("Subject")
ax[2].set_ylabel("Average Marks")
for b in bars:
    ax[2].annotate(f"{b.get_height():.1f}",
                   (b.get_x() + b.get_width() / 2, b.get_height()),
                   ha="center", va="bottom")
ax[2].legend()
ax[2].grid(axis="y", alpha=0.5)

fig.suptitle("Student Performance Dashboard", fontsize=15)
plt.tight_layout()
plt.savefig("q9_subplots.png", dpi=300, bbox_inches="tight")
plt.show()
