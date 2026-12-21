# Program 12.7: Training a model is optimisation - linear regression by gradient descent
import numpy as np

x = np.array([1., 2., 3., 4., 5., 6.])
y = np.array([2.4, 3.1, 4.8, 5.2, 6.9, 7.3])      # the data of Chapter 8
a, b = 0.0, 0.0
lr = 0.02
for epoch in range(1, 5001):
    pred = a + b * x
    err = pred - y
    loss = np.mean(err**2)                         # mean squared error
    grad_a, grad_b = 2 * np.mean(err), 2 * np.mean(err * x)
    a, b = a - lr * grad_a, b - lr * grad_b
    if epoch in (1, 10, 100, 1000, 5000):
        print(f"epoch {epoch:5d}: loss = {loss:.6f}, a = {a:.5f}, b = {b:.5f}")
print("Least squares (Chapter 8): a = 1.32000, b = 1.03714")
