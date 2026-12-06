from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score


# get flowers dataset
iris = load_iris()

X = iris.data[:, [2, 3]]

y = iris.target


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.5,random_state=42
)


# create neural network model
model = make_pipeline(
    StandardScaler(),
    MLPClassifier(
        hidden_layer_sizes=(16,8,4),
        max_iter=10000,
        learning_rate_init=0.01,
        random_state=42
    )
)

# train neural network
model.fit(X_train, y_train)


prediction = model.predict(X_test)

accuracy = accuracy_score(y_test, prediction)


print(f"Accuracy : {accuracy}")
