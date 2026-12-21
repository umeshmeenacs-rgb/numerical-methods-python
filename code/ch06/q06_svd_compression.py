# Program 6.16: The singular value decomposition and low-rank approximation
import numpy as np

x = np.linspace(-1, 1, 120)
X, Y = np.meshgrid(x, x)
R = np.sqrt(X**2 + Y**2)
img = (np.exp(-((R - 0.6) / 0.08)**2)            # a ring
       + 1.0 * (np.abs(X + Y) < 0.12)             # a diagonal stripe
       + 0.6 * ((X - 0.2)**2 + (Y + 0.3)**2 < 0.05))   # a small disc
U, s, Vt = np.linalg.svd(img)
print("Largest singular values:", np.round(s[:6], 3))
for k in [1, 5, 10, 20, 40]:
    approx = (U[:, :k] * s[:k]) @ Vt[:k]
    err = np.linalg.norm(img - approx) / np.linalg.norm(img)
    store = k * (2 * 120 + 1) / 120**2
    print(f"rank {k:2d}: relative error {err:.4f}, storage {store:.1%} of the full image")
