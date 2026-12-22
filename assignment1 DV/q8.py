# Q8: Monthly sales charts
import pandas as pd
import matplotlib.pyplot as plt

s = pd.read_csv("monthly_sales.csv")

# Line chart
plt.figure(figsize=(9, 5))
plt.plot(s["Month"], s["Sales"], marker="o", color="blue", label="Sales (Rs.)")
plt.title("Monthly Sales - Line Chart")
plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.savefig("q8_line_chart.png", dpi=300, bbox_inches="tight")
plt.show()

# Bar chart
plt.figure(figsize=(9, 5))
plt.bar(s["Month"], s["Sales"], color="teal", label="Sales (Rs.)")
plt.title("Monthly Sales - Bar Chart")
plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.savefig("q8_bar_chart.png", dpi=300, bbox_inches="tight")
plt.show()
