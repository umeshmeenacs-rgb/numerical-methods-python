# Program E.2: The learning rate - too small is slow, too large diverges
# Loss L(w) = 0.5 w^T A w with eigenvalues 1 and 10: gradient descent is stable only for eta < 2/10.
import numpy as np

A = np.diag([1.0, 10.0])
print("  eta     iterations to |w| < 1e-6     final |w|")
for eta in [0.01, 0.05, 0.1, 0.18, 0.199, 0.21]:
    w = np.array([1.0, 1.0])
    for k in range(1, 5001):
        w = w - eta * (A @ w)
        if np.linalg.norm(w) < 1e-6 or np.linalg.norm(w) > 1e6:
            break
    status = f"{k:8d}" if np.linalg.norm(w) < 1e-6 else "  diverged" if np.linalg.norm(w) > 1e6 else "  not yet"
    print(f"{eta:6.3f}   {status:>26}        {np.linalg.norm(w):10.3e}")
print("Fastest: eta = 2/(lambda_min + lambda_max) =", round(2 / 11, 4))
