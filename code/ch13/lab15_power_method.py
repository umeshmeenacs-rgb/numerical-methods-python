# Lab 15: power method for the dominant eigenvalue
import numpy as np
A = np.array([[1., 3., -1.], [3., 2., 4.], [-1., 4., 10.]]); x = np.array([0., 0., 1.]); lam = 0
for k in range(1, 200):
    y = A @ x; i = np.argmax(abs(y)); new = y[i] / x[i] if x[i] != 0 else y[i]; x = y / y[i]
    if abs(new - lam) < 1e-6: break
    lam = new
print(f"lambda = {new:.4f}, x = {np.round(x, 4)} after {k} iterations")
