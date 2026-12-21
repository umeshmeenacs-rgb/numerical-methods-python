# Program 12.12: Momentum and stochastic gradient descent
import numpy as np

grad = lambda v: np.array([2 * v[0], 20 * v[1]])     # f = x^2 + 10 y^2
def run(lr, beta, tol=1e-6):
    v = np.array([10.0, 1.0]); m = np.zeros(2)
    for k in range(1, 10000):
        m = beta * m - lr * grad(v)
        v = v + m
        if np.linalg.norm(v) < tol:
            return k
print("plain gradient descent (lr 0.09)       :", run(0.09, 0.0), "steps")
print("with momentum (lr 0.05, beta 0.6)      :", run(0.05, 0.6), "steps")

# Stochastic gradient descent: fit y = a + b x using ONE random point per step
rng = np.random.default_rng(0)
x = rng.uniform(0, 10, 1000); y = 3 + 2 * x + rng.normal(0, 1, 1000)
a = b = 0.0
for step in range(1, 20001):
    i = rng.integers(1000)
    e = a + b * x[i] - y[i]
    lr = 0.01 / (1 + step / 2000)
    a, b = a - lr * e, b - lr * e * x[i]
print(f"SGD after 20000 single-point steps: a = {a:.3f}, b = {b:.3f}  (data made with a = 3, b = 2)")
print("least squares on all points       :", np.round(np.polyfit(x, y, 1)[::-1], 3))
