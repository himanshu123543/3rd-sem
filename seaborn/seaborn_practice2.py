import seaborn as sns
import matplotlib.pyplot as plt

marks = [50, 60, 70, 80, 90]

sns.set_theme("darkgrid")

sns.histplot(marks)

plt.show()