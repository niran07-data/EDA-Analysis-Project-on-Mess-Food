import numpy as np
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load MNIST
X, y = fetch_openml('mnist_784', version=1, return_X_y=True, as_frame=False)
X = X / 255.0   # normalize
y = (y == '1').astype(int)  # binary: 1 if digit is "1", else 0

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# Simple Perceptron


class Perceptron:
    def __init__(self, lr=0.01, n_iter=10):
        self.lr = lr
        self.n_iter = n_iter

    def fit(self, X, y):
        self.w = np.zeros(X.shape[1])
        self.b = 0
        for _ in range(self.n_iter):
            for xi, target in zip(X, y):
                linear = np.dot(xi, self.w) + self.b
                y_pred = 1 if linear >= 0 else 0
                update = self.lr * (target - y_pred)
                self.w += update * xi
                self.b += update
        return self

    def predict(self, X):
        linear = np.dot(X, self.w) + self.b
        return np.where(linear >= 0, 1, 0)


# Train
p = Perceptron(lr=0.01, n_iter=10)
p.fit(X_train[:2000], y_train[:2000])  # use subset for speed
y_pred = p.predict(X_test[:2000])

print("Perceptron Accuracy (0 vs 1):", accuracy_score(y_test[:2000], y_pred))
