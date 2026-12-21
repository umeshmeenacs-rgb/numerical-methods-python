# Program 6.14: A Markov chain - long-run shares are an eigenvector for eigenvalue 1
# Customers switch each month between three mobile networks P, Q, R.
import numpy as np

P = np.array([[0.80, 0.10, 0.15],     # column j: where customers of network j go next month
              [0.15, 0.85, 0.10],
              [0.05, 0.05, 0.75]])
x = np.array([1/3, 1/3, 1/3])
for month in range(1, 61):
    x = P @ x
    if month in (1, 2, 6, 12, 60):
        print(f"month {month:2d}: shares = {np.round(x, 4)}")
w, V = np.linalg.eig(P)
k = np.argmin(abs(w - 1))
v = np.real(V[:, k]); v = v / v.sum()
print("eigenvector for lambda = 1 :", np.round(v, 4))
print("eigenvalues:", np.round(w, 4), " |lambda| =", np.round(np.abs(w), 4))
