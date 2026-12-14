import os
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")
MODEL_PATH = os.path.join(MODEL_DIR, "model.joblib")
df = pd.DataFrame({
    "sweetness": [
        2, 3, 3, 4, 4, 5, 3, 4,
        6, 7, 7, 8, 8, 9, 6, 7,
        5, 6, 7, 8, 8, 9, 7, 6,
    ],
    "sourness": [
        9, 8, 7, 8, 7, 6, 9, 6,
        3, 2, 3, 2, 1, 1, 4, 3,
        4, 3, 2, 3, 2, 1, 4, 2,
    ],
    "weight_g": [
        85, 90, 100, 110, 95, 105, 115, 120,
        140, 150, 155, 160, 170, 180, 135, 145,
        170, 190, 200, 210, 220, 230, 195, 185,
    ],
    "fruit": ["Lemon"] * 8 + ["Orange"] * 8 + ["Apple"] * 8,
})

X = df[["sweetness", "sourness", "weight_g"]]
y = df["fruit"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
print("Training:", X_train.shape)
print("Testing:", X_test.shape)
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print("Actual:", y_test.tolist())
print("Predicted:", y_pred.tolist())
print(f"Accuracy: {acc * 100:.2f}%")

labels = ["Apple", "Lemon", "Orange"]
cm = confusion_matrix(y_test, y_pred, labels=labels)
print("\nConfusion Matrix (rows=Actual, cols=Predicted) [Apple, Lemon, Orange]:")
print(cm)

print("\nDecision Tree Rules:")
print(export_text(model, feature_names=["sweetness", "sourness", "weight_g"]))

os.makedirs(MODEL_DIR, exist_ok=True)
joblib.dump({"model": model, "accuracy": acc}, MODEL_PATH)
print(f"\nSaved model and accuracy to {MODEL_PATH}")