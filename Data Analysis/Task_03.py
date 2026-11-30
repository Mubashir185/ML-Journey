import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
np.random.seed(3)
area = np.random.randint(800, 2501, size=30)
bedrooms = np.random.randint(1, 5, size=30)
noise = np.random.randint(-20, 21, size=30)
price = area // 20 + bedrooms * 8 + noise
houses = pd.DataFrame({
    "area": area,
    "bedrooms": bedrooms,
    "price": price
})
print("First three houses:")
print(houses.head(3))
print("\nCorrelation with price:")
print(houses.corr()["price"])
print("\nAverage price by bedrooms:")
print(houses.groupby("bedrooms")["price"].mean().round(1))
large_houses = houses[
    (houses["area"] > 2000) &
    (houses["bedrooms"] >= 3)
]
print("\nLarge houses (area > 2000, 3+ bedrooms):",
      len(large_houses))
expensive = houses.sort_values(
    by="price", ascending=False
).head(3)
print("\nThree most expensive houses:")
print(expensive)
X = houses[["area", "bedrooms"]]
y = houses["price"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1
)
print("\nTraining and testing shapes:")
print("train:", X_train.shape, "test:", X_test.shape)
cheapest = houses.sort_values(
    by="price", ascending=True
).head(1)
print("\nCheapest house:")
print(cheapest)
