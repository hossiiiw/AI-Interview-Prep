import pandas as pd
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeRegressor

data = {
    "area": [80, 100, 120, 150, 90, 110, 130, 160, 95, 140],
    "rooms": [2, 2, 3, 3, 2, 3, 3, 4, 2, 3],
    "age": [5, 10, 3, 2, 8, 4, 6, 1, 7, 3],
    "price": [3, 4, 5, 7, 3.5, 4.5, 5.5, 8, 3.8, 6.5]
}

df = pd.DataFrame(data)
model = DecisionTreeRegressor(random_state=42)

X = df[["area", "rooms", "age"]]
y = df["price"]

scores = cross_val_score(
    model,
    X,
    y,
    cv=5,
    scoring="r2"
)

print(scores)
print(scores.mean())
