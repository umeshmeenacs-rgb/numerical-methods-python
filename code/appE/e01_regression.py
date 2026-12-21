# Program E.1: Linear regression three ways - normal equations, QR (lstsq) and gradient descent
import numpy as np

rng = np.random.default_rng(1)
n = 200
X = np.column_stack([np.ones(n), rng.uniform(0, 10, n), rng.uniform(0, 5, n)])
w_true = np.array([2.0, 1.5, -0.8])
y = X @ w_true + rng.normal(0, 1.0, n)

w_ne = np.linalg.solve(X.T @ X, X.T @ y)                 # normal equations (Chapter 8)
w_qr = np.linalg.lstsq(X, y, rcond=None)[0]             # QR/SVD based, more stable
w = np.zeros(3); eta = 0.01
for it in range(20000):                                  # gradient descent (Chapter 12)
    grad = X.T @ (X @ w - y) / n
    w -= eta * grad
    if np.linalg.norm(grad) < 1e-8:
        break
print("true weights      :", w_true)
print("normal equations  :", np.round(w_ne, 5))
print("lstsq (QR / SVD)  :", np.round(w_qr, 5))
print(f"gradient descent  : {np.round(w, 5)}  after {it + 1} iterations")
print("condition number of X^T X:", round(np.linalg.cond(X.T @ X), 1))
