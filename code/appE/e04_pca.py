# Program E.4: Principal component analysis with the SVD (Chapter 6)
import numpy as np

rng = np.random.default_rng(4)
n = 500
t = rng.normal(0, 3, n)
data = np.column_stack([t + rng.normal(0, 0.5, n), 0.6 * t + rng.normal(0, 0.5, n), rng.normal(0, 0.4, n)])
centred = data - data.mean(axis=0)
U, s, Vt = np.linalg.svd(centred, full_matrices=False)
var = s**2 / (n - 1)
print("principal directions (rows):"); print(np.round(Vt, 4))
print("variance along each       :", np.round(var, 4))
print("fraction of variance      :", np.round(var / var.sum(), 4))
proj = centred @ Vt[:1].T @ Vt[:1]
print(f"keeping 1 of 3 components keeps {var[0] / var.sum() * 100:.1f}% of the variance; RMS reconstruction error {np.sqrt(np.mean((centred - proj)**2)):.4f}")
