import numpy as np

# Activation and derivative


def sigmoid(x): return 1/(1+np.exp(-x))


# XOR dataset
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

np.random.seed(1)
W1 = np.random.randn(2, 2)   # input -> hidden (2 neurons)
b1 = np.zeros((1, 2))
W2 = np.random.randn(2, 1)   # hidden -> output (1 neuron)
b2 = np.zeros((1, 1))

lr = 0.5
epochs = 10000

for epoch in range(epochs):
    # forward
    z1 = X.dot(W1) + b1
    a1 = sigmoid(z1)
    z2 = a1.dot(W2) + b2
    a2 = sigmoid(z2)
    # loss (MSE)
    loss = np.mean((a2 - y)**2)
    # backprop (vectorized)
    dA2 = 2*(a2 - y)/X.shape[0]
    dZ2 = dA2 * (a2*(1-a2))
    dW2 = a1.T.dot(dZ2)
    db2 = np.sum(dZ2, axis=0, keepdims=True)
    dA1 = dZ2.dot(W2.T)
    dZ1 = dA1 * (a1*(1-a1))
    dW1 = X.T.dot(dZ1)
    db1 = np.sum(dZ1, axis=0, keepdims=True)
    # update
    W2 -= lr * dW2
    b2 -= lr * db2
    W1 -= lr * dW1
    b1 -= lr * db1

# Predictions
z1 = X.dot(W1) + b1
a1 = sigmoid(z1)
a2 = sigmoid(a1.dot(W2) + b2)
print("Predictions:\n", np.round(a2, 3))
print("Targets:\n", y)
