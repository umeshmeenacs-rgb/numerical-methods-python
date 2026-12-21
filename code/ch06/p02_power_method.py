# Program 6.2: The power method for the dominant eigenvalue
import numpy as np

def power_method(A, x0, tol=1e-8, max_iter=200):
    x = x0 / np.max(np.abs(x0))
    lam_old = 0.0
    print(f"{'k':>3} {'lambda (scale)':>16} {'Rayleigh quotient':>18}   x_k")
    for k in range(1, max_iter + 1):
        y = A @ x
        i = np.argmax(np.abs(y))               # position of the largest entry
        lam = y[i] / x[i]                      # ratio of new to old at that position
        x = y / y[i]                           # scale so the largest entry is 1
        rq = (x @ A @ x) / (x @ x)             # Rayleigh quotient
        print(f"{k:3d} {lam:16.10f} {rq:18.12f}   {np.round(x, 6)}")
        if abs(lam - lam_old) < tol:
            return lam, x, k
        lam_old = lam
    return lam, x, max_iter

A = np.array([[2., -1., 0.],
              [-1., 2., -1.],
              [0., -1., 2.]])
lam, v, k = power_method(A, np.array([1., 0., 0.]))
print(f"\nDominant eigenvalue = {lam:.8f} (exact 2 + sqrt(2) = {2 + np.sqrt(2):.8f})")
print("Eigenvector =", np.round(v, 6), " (exact [-0.707107, 1, -0.707107] up to sign/scale)")
