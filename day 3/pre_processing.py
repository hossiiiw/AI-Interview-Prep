import pandas as pd
from sklearn.preprocessing import LabelEncoder


df = pd.read_csv("./data.csv")
print(df)


print("---------Missing Value---------")
# df.dropna(inplace=True)
df["age"] = df["age"].fillna(df["age"].mean(numeric_only=True))
print(df)


print("--------Duplicate Data----------")
# print(df.duplicated())
# print(df.duplicated().sum())
df.drop_duplicates(inplace=True)
print(df)


print("----------Outlier---------")
data = pd.Series(df["salary"])

Q1 = data.quantile(0.25)
Q3 = data.quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = data[
    (data < lower) | (data > upper)
]

print(outliers)

print("--------------Encoding-----------")
# Label Encoding
encoder = LabelEncoder()
result = encoder.fit_transform(data)
print(result)
# One-Hot Encoding
print("One-Hot Encoding")
result_2 = pd.get_dummies(df, columns=["age", "salary", "id"], dtype=int)
result_3 = pd.get_dummies(result_2 , columns=["name"] , dtype=str)
print(result_3)
