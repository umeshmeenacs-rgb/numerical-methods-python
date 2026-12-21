# Lab 40: The simplex method: maximise 3x + 5y s.t. x <= 4, 2y <= 12, 3x + 2y <= 18
import numpy as np
T = np.array([[1., 0, 1, 0, 0, 4], [0, 2, 0, 1, 0, 12], [3, 2, 0, 0, 1, 18], [-3, -5, 0, 0, 0, 0]])
basis = [2, 3, 4]; names = ["x", "y", "s1", "s2", "s3"]
while T[-1, :-1].min() < 0:
    col = int(np.argmin(T[-1, :-1]))
    ratios = [T[i, -1] / T[i, col] if T[i, col] > 0 else np.inf for i in range(3)]
    row = int(np.argmin(ratios)); T[row] /= T[row, col]
    for i in range(4):
        if i != row: T[i] -= T[i, col] * T[row]
    basis[row] = col; print(f"pivot: {names[col]} enters, z = {T[-1, -1]:.1f}")
print(", ".join(f"{names[b]} = {T[i, -1]:.2f}" for i, b in enumerate(basis)), f"| maximum = {T[-1, -1]:.1f}")
