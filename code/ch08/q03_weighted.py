# Program 8.11: Weighted least squares - trusting precise measurements more
import numpy as np

x = np.array([1., 2., 3., 4., 5., 6.])
y = np.array([2.1, 3.9, 6.2, 7.8, 10.5, 11.6])
sigma = np.array([0.1, 0.1, 0.1, 0.1, 1.0, 1.0])   # last two readings are 10 times less precise
w = 1 / sigma**2
A = np.column_stack([np.ones_like(x), x])
W = np.diag(w)
c_ord = np.linalg.solve(A.T @ A, A.T @ y)
c_w = np.linalg.solve(A.T @ W @ A, A.T @ W @ y)
print(f"ordinary least squares : y = {c_ord[0]:.4f} + {c_ord[1]:.4f} x")
print(f"weighted least squares : y = {c_w[0]:.4f} + {c_w[1]:.4f} x")
print("np.polyfit with w = 1/sigma gives:", np.round(np.polyfit(x, y, 1, w=1 / sigma)[::-1], 4))
