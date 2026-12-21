# Program 1.9: Broadcasting - arrays of different shapes working together
import numpy as np

col = np.array([[1], [2], [3]])        # shape (3, 1)
row = np.array([10, 20, 30, 40])       # shape (4,)
print("col.shape =", col.shape, " row.shape =", row.shape)
print("col + row =\n", col + row)      # shape (3, 4)

# A multiplication table in one line
n = np.arange(1, 6)
print("\nMultiplication table:\n", n[:, None] * n[None, :])

# Hilbert matrix a_ij = 1/(i + j - 1) without loops
i = np.arange(1, 5)
H = 1.0 / (i[:, None] + i[None, :] - 1)
print("\nHilbert matrix H_4 =\n", np.round(H, 4))
