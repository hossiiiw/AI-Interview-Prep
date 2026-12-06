from sklearn.metrics import accuracy_score

y_true = [1, 0, 0, 1, 1, 0, 0, 1, 0, 1]

y_predict = [1, 1, 0, 1, 1, 0, 0, 1, 0, 0]


accuracy = accuracy_score(y_true, y_predict)

print(accuracy)
