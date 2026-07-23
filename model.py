import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

df = pd.read_csv("data.csv")
df = df.dropna(subset=["Age"])

df["Sex_num"] = df["Sex"].map({"male": 0, "female": 1})

X = df[["Pclass", "Sex_num", "Age"]]
y = df["Survived"]
X = df[["Pclass", "Sex_num", "Age", "SibSp", "Fare"]]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)
print("Baseline (always predict 0):", (y_test == 0).mean())
print("Model Coefficients:")
for feature, coef in zip(X.columns, model.coef_[0]):
    print(f"  {feature}: {coef:.4f}")
print("Model Intercept:", model.intercept_[0])
preds = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, preds))