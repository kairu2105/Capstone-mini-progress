import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")
pivot = df.groupby(["Pclass", "Sex"])["Survived"].mean().unstack()
pivot.plot(kind="bar")
plt.title("Survival Rate by Class and Sex")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")
plt.legend(title="Sex")
plt.savefig("chart2.png")
plt.show()