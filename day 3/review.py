import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

df = pd.read_csv("./data.csv")
df["age"] = df["age"].fillna(df["age"].median())
print(df)

reall_data = [1, 1, 0, 0, 1, 1, 0, 0]

pred_data = [1, 1, 0, 0, 0, 0, 1, 0]


accuracy = accuracy_score(reall_data, pred_data)
precision = precision_score(reall_data, pred_data)
recall = recall_score(reall_data, pred_data)
f1 = f1_score(reall_data, pred_data)


print(f"Accuracy : {accuracy}")
print(f"Precision : {precision}")
print(f"Recall : {recall}")
print(f"F1_score : {f1}")
