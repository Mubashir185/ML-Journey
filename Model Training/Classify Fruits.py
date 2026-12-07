import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
df = pd.DataFrame({
    "sweetness": [2, 3, 3, 4, 4, 5, 6, 7, 7, 8, 8, 9],
    "sourness": [9, 8, 7, 8, 7, 6, 3, 2, 3, 2, 1, 1],
    "fruit": ["Lemon"] * 6 + ["Orange"] * 6,
})
X = df[["sweetness", "sourness"]]
y = df["fruit"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
print("train:", X_train.shape, "test:", X_test.shape)
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Actual:", y_test.tolist())
print("Predicted:", y_pred.tolist())
print(f"Accuracy: {accuracy * 100:.2f}%")
new_fruit = pd.DataFrame({"sweetness": [8], "sourness": [3]})
predicted_fruit = model.predict(new_fruit)[0]
print("Predicted fruit:", predicted_fruit)