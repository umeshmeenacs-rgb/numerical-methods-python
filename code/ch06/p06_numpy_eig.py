# Program 6.6: Library eigenvalue functions and the companion matrix
import numpy as np

A = np.array([[4., 1., 2.], [1., 3., 0.], [2., 0., 5.]])
w, V = np.linalg.eigh(A)            # for symmetric matrices: real, sorted, orthonormal
print("eigh eigenvalues:", np.round(w, 6))
print("V^T V = I ?", np.allclose(V.T @ V, np.eye(3)))
print("trace(A) = sum of eigenvalues:", np.trace(A), "=", round(w.sum(), 10))
print("det(A) = product of eigenvalues:", round(np.linalg.det(A), 6), "=", round(np.prod(w), 6))

# The roots of x^3 - 2x - 5 are the eigenvalues of its companion matrix
C = np.array([[0., 2., 5.],
              [1., 0., 0.],
              [0., 1., 0.]])
print("\nCompanion matrix eigenvalues:", np.round(np.linalg.eigvals(C), 6))
print("np.roots([1, 0, -2, -5])    :", np.round(np.roots([1, 0, -2, -5]), 6))
