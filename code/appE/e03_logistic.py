# Program E.3: Logistic regression by gradient descent and by Newton's method
import numpy as np

rng = np.random.default_rng(3)
n = 300
x0 = rng.normal([-1.0, -1.0], 1.0, size=(n // 2, 2))
x1 = rng.normal([1.5, 1.2], 1.0, size=(n // 2, 2))
X = np.column_stack([np.ones(n), np.vstack([x0, x1])]); y = np.r_[np.zeros(n // 2), np.ones(n // 2)]
sigma = lambda z: 1 / (1 + np.exp(-z))
loss = lambda w: -np.mean(y * np.log(sigma(X @ w)) + (1 - y) * np.log(1 - sigma(X @ w)))

w = np.zeros(3)
for k in range(1, 100001):
    g = X.T @ (sigma(X @ w) - y) / n
    w -= 0.5 * g
    if np.linalg.norm(g) < 1e-6: break
print(f"gradient descent: w = {np.round(w, 4)}, loss {loss(w):.6f}, {k} iterations")

w = np.zeros(3)
for k in range(1, 50):
    p = sigma(X @ w)
    g = X.T @ (p - y) / n
    H = (X.T * (p * (1 - p))) @ X / n             # Hessian
    w -= np.linalg.solve(H, g)                     # Newton step (Chapter 12)
    if np.linalg.norm(g) < 1e-10: break
print(f"Newton's method : w = {np.round(w, 4)}, loss {loss(w):.6f}, {k} iterations")
print(f"training accuracy: {np.mean((sigma(X @ w) > 0.5) == y) * 100:.1f}%")
