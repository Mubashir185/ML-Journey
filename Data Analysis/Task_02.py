import pandas as pd
import numpy as np
members = pd.DataFrame({
    "age": [25, 32, 28, 45, 32, 38, 29, 25],
    "plan": ["Basic", "Premium", "Basic", "Premium",
             "Premium", "Basic", "Premium", "Basic"],
    "visits_per_week": [3, 5, np.nan, 4, 5, np.nan, 6, 3],
    "renewed": [0, 1, 0, 1, 1, 0, 1, 0]
})
print("Missing values:")
print(members.isnull().sum())
median_visits = members["visits_per_week"].median()
members["visits_per_week"] = members["visits_per_week"].fillna(
    median_visits
)
members = members.drop_duplicates()
print("\nShape after cleaning:", members.shape)
members["plan"] = members["plan"].map({
    "Basic": 0,
    "Premium": 1
})
X = members.drop("renewed", axis=1)
y = members["renewed"]
print("\nX:", X.shape, "y:", y.shape)
print("\nFirst two rows of X:")
print(X.head(2).to_numpy())
print("\nRenewal counts:")
print(members["renewed"].value_counts())