import pandas as pd


df = pd.DataFrame({
    "area": [120, 90, 120, 150, 110],
    "rooms": [3, None, 3, 4, 2],
    "city": ["Tehran", "Shiraz", "Tehran", "Isfahan", "Tehran"],
    "price": [5000, 3000, 5000, 7000, 4000]
})

print(df)
print("--------------------")
df["rooms"] = df["rooms"].fillna(df["rooms"].median())
print(df)

df.drop_duplicates(inplace=True)
print(df)

df = pd.get_dummies(df, columns=["city"], dtype=int)
print(df)
