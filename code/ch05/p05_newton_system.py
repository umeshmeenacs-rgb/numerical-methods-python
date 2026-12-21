# Program 5.6: Newton's method for a system of nonlinear equations
#   f1(x, y) = x^2 + y^2 - 4 = 0      (circle of radius 2)
#   f2(x, y) = x y - 1 = 0             (hyperbola)
import numpy as np

def F(v):
    x, y = v
    return np.array([x**2 + y**2 - 4, x*y - 1])

def J(v):
    x, y = v
    return np.array([[2*x, 2*y],
                     [y,   x]])

def newton_system(F, J, v0, tol=1e-12, max_iter=30):
    v = np.array(v0, dtype=float)
    print(f"{'k':>3} {'x':>18} {'y':>18} {'|F|':>11}")
    for k in range(1, max_iter + 1):
        dv = np.linalg.solve(J(v), -F(v))      # solve J dv = -F, never invert J
        v = v + dv
        print(f"{k:3d} {v[0]:18.14f} {v[1]:18.14f} {np.linalg.norm(F(v)):11.2e}")
        if np.linalg.norm(dv) < tol:
            return v
    return v

v = newton_system(F, J, [2.0, 0.5])
print("Solution:", v)
from scipy.optimize import fsolve
print("fsolve from (0.5, 2):", fsolve(F, [0.5, 2.0], fprime=J))
