import numpy as np

# AND gate dataset
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 0, 0, 1])
# Inputs: all combinations of 2 binary values (AND truth table).
# Outputs: AND gate rule → only [1,1] gives 1, everything else is 0.


# initialize
np.random.seed(0)
w = np.random.randn(2)
b = 0.0
lr = 0.1
# w (weights) are initialized randomly (but reproducible because of seed).
# b (bias) starts at 0.
# lr is the learning rate.

# Training (Perceptron learning rule)
for epoch in range(10):
    for xi, yi in zip(X, y):
        z = np.dot(xi, w) + b
        y_pred = 1 if z > 0 else 0
        error = yi - y_pred
        w += lr * error * xi
        b += lr * error

# This is the Perceptron Learning Rule:

# Compute weighted sum: z = w·x + b
# Prediction: y_pred = step(z)
# step function = 1 if z > 0, else 0
# Error: error = target - prediction

# Update:
# w = w + lr * error * x
# b = b + lr * error

# 👉 Intuition: if the perceptron is wrong, adjust the weights so that next time it is closer to the correct classification.

print("Weights:", w, "Bias:", b)
# Test
for xi in X:
    print(xi, "->", 1 if np.dot(xi, w) + b > 0 else 0)
