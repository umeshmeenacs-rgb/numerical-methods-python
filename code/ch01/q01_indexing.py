# Program 1.8: Indexing and slicing NumPy arrays
import numpy as np

x = np.arange(10, 20)            # 10, 11, ..., 19
print("x          =", x)
print("x[0], x[-1] =", x[0], x[-1])
print("x[2:5]     =", x[2:5], "  (positions 2, 3, 4)")
print("x[::2]     =", x[::2], "  (every second element)")
print("x[::-1]    =", x[::-1], "  (reversed)")
print("x[x > 15]  =", x[x > 15], "  (boolean mask)")

A = np.arange(1, 13).reshape(3, 4)
print("\nA =\n", A)
print("A[1, 2]    =", A[1, 2], "  (row 1, column 2, counting from 0)")
print("A[0]       =", A[0], "  (first row)")
print("A[:, 1]    =", A[:, 1], "  (second column)")
print("A[1:, 2:]  =\n", A[1:, 2:])
