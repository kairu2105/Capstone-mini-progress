import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

df.groupby("Pclass")["Survived"].mean().plot(kind="bar", ax=axes[0])
axes[0].set_title("Survival Rate by Class")
axes[0].set_xlabel("Passenger Class")
axes[0].set_ylabel("Survival Rate")

pivot = df.groupby(["Pclass", "Sex"])["Survived"].mean().unstack()
pivot.plot(kind="bar", ax=axes[1])
axes[1].set_title("Survival Rate by Class and Sex")
axes[1].set_xlabel("Passenger Class")
axes[1].set_ylabel("Survival Rate")
axes[1].legend(title="Sex")

fig.suptitle("Titanic Survival: Key Patterns", fontsize=14)
plt.tight_layout()
plt.savefig("dashboard.png")
plt.show()