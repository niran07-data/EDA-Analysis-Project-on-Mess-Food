import matplotlib.pyplot as plt

# Points
for xi, yi in zip(x, y):
    if yi == 0:
        plt.scatter(xi[0], xi[1], color='red', marker='o')
    else:
        plt.scatter(xi[0], xi[1], color='blue', marker='x')

# Decision boundary line
x1 = np.linspace(-0.5, 1.5, 100)
x2 = -(w[0] * x1 + b) / w[1]
plt.plot(x1, x2, color='green')

plt.xlabel("x1")
plt.ylabel("x2")
plt.title("Decision Boundary for AND Gate Perceptron")
plt.grid(True)
plt.show()
