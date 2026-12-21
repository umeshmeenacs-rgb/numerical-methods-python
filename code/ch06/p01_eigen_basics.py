# Program 6.1: Eigenvalues and eigenvectors - meaning and a check
import numpy as np
import sympy as sp

A = np.array([[2., 1.],
              [1., 2.]])
vals, vecs = np.linalg.eigh(A)          # eigh: for symmetric matrices
print("Eigenvalues :", vals)
print("Eigenvectors (columns):\n", np.round(vecs, 6))
for lam, v in zip(vals, vecs.T):
    print(f"lambda = {lam:.1f}:  A v = {np.round(A @ v, 6)},  lambda v = {np.round(lam * v, 6)}")

# Characteristic polynomial det(A - lambda I) = 0, exactly
lam = sp.symbols("lambda")
p = sp.Matrix([[2, 1], [1, 2]]).charpoly(lam)
print("Characteristic polynomial:", sp.factor(p.as_expr()))

# A vector that is NOT an eigenvector changes direction
w = np.array([1., 0.])
print("A [1, 0] =", A @ w, "(direction changed)")
