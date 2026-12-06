from sklearn.metrics import precision_score

y_true = [1,1,1,1,0,0,0,0,0,0]

y_predict = [1,1,1,1,1,1,0,0,0,0]


precision = precision_score(y_true , y_predict)

print(precision)