from sklearn.metrics import f1_score

y_true = [1,1,1,0,0,0]
y_pred = [1,1,0,0,1,0]

result = f1_score(y_true , y_pred)
print(result) 