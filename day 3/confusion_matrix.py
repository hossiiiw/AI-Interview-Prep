from sklearn.metrics import confusion_matrix

y_true = [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]

y_pred = [1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0]

result = confusion_matrix(y_true , y_pred)

print(result)