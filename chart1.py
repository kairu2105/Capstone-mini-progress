import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")
df.groupby("Pclass")["Survived"].mean().plot(kind="bar")
plt.title("Survival Rate by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")
plt.savefig("chart1.png")
plt.show()