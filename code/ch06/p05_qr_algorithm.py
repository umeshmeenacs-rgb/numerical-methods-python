# Program 6.5: The basic QR algorithm
import numpy as np

A = np.array([[2., -1., 0.], [-1., 2., -1.], [0., -1., 2.]])
Ak = A.copy()
for k in range(1, 31):
    Q, R = np.linalg.qr(Ak)
    Ak = R @ Q                    # similar to A: same eigenvalues
    if k in (1, 2, 5, 10, 30):
        print(f"After {k:2d} QR steps, diagonal = {np.round(np.diag(Ak), 6)}, "
              f"largest off-diagonal = {np.max(np.abs(np.tril(Ak, -1))):.1e}")
print("Exact eigenvalues: 2+sqrt2, 2, 2-sqrt2 =",
      np.round([2 + np.sqrt(2), 2, 2 - np.sqrt(2)], 6))
