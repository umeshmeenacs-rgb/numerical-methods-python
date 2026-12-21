# Program 6.9: Principal component analysis (PCA) is an eigenvalue problem
import numpy as np

rng = np.random.default_rng(7)
n = 200
height = rng.normal(165, 8, n)                        # cm (synthetic data)
weight = 0.9 * (height - 165) + rng.normal(60, 4, n)  # kg, related to height
X = np.column_stack([height, weight])
Xc = X - X.mean(axis=0)
C = Xc.T @ Xc / (n - 1)                               # covariance matrix (symmetric)
vals, vecs = np.linalg.eigh(C)
order = np.argsort(vals)[::-1]
vals, vecs = vals[order], vecs[:, order]
print("Covariance matrix:\n", np.round(C, 3))
print("Eigenvalues (variances along principal axes):", np.round(vals, 3))
print("Share of variance explained by first component:", f"{vals[0] / vals.sum():.1%}")
print("First principal direction:", np.round(vecs[:, 0], 4))
