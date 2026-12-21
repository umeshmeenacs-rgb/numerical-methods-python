# Program 6.10: Gerschgorin discs - where can the eigenvalues be?
import numpy as np

A = np.array([[10., 1., 0.5], [0.2, 8., 0.3], [1., -1., 2.]])
for i in range(3):
    radius = np.sum(np.abs(A[i])) - abs(A[i, i])
    print(f"Disc {i + 1}: centre {A[i, i]:5.1f}, radius {radius:.1f} -> [{A[i, i] - radius:.1f}, {A[i, i] + radius:.1f}]")
print("Eigenvalues:", np.round(np.linalg.eigvals(A), 4))
