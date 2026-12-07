import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
df = pd.DataFrame({
    "speed": [2, 3, 4, 5, 6, 7, 8],
    "strength": [3, 4, 5, 6, 5, 5, 5],
    "level": [
        "Beginner",
        "Beginner",
        "Beginner",
        "Beginner",
        "Advanced",
        "Advanced",
        "Beginner",
    ],
})
new_player = pd.DataFrame({"speed": [9], "strength": [5]})
X = df[["speed", "strength"]]
y = df["level"]
knn_k1 = KNeighborsClassifier(n_neighbors=1)
knn_k1.fit(X, y)
pred_k1 = knn_k1.predict(new_player)[0]
knn_k3 = KNeighborsClassifier(n_neighbors=3)
knn_k3.fit(X, y)
pred_k3 = knn_k3.predict(new_player)[0]
knn_k5 = KNeighborsClassifier(n_neighbors=5)
knn_k5.fit(X, y)
pred_k5 = knn_k5.predict(new_player)[0]
print(f"K = 1: {pred_k1}")
print(f"K = 3: {pred_k3}")
print(f"K = 5: {pred_k5}")