# Program 1.2: NumPy arrays and vectorised arithmetic
import numpy as np

x = np.array([1.0, 2.0, 3.0, 4.0])
print("x       =", x)
print("x + 10  =", x + 10)
print("x ** 2  =", x ** 2)
print("sqrt(x) =", np.round(np.sqrt(x), 4))
print("sum, mean, max:", x.sum(), x.mean(), x.max())

# Evenly spaced points: the basis of every plot and table in this book
t = np.linspace(0, 1, 5)
print("linspace(0, 1, 5) =", t)

# Matrices and matrix-vector products
A = np.array([[2.0, 1.0],
              [1.0, 3.0]])
b = np.array([3.0, 5.0])
print("A @ b =", A @ b)
print("Solution of A x = b:", np.linalg.solve(A, b))
print("Shape of A:", A.shape, " data type:", A.dtype)
