from sklearn.metrics import mean_squared_error


reall_price = [10, 12, 20]
pred_price = [11, 11, 18]

mse = mean_squared_error(reall_price, pred_price)

print(mse)
