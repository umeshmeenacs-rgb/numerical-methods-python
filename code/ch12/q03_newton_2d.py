# Program 12.11: Newton's method in two variables with gradient and Hessian
import numpy as np

f = lambda v: (v[0] - 2)**4 + (v[0] - 2 * v[1])**2
grad = lambda v: np.array([4 * (v[0] - 2)**3 + 2 * (v[0] - 2 * v[1]), -4 * (v[0] - 2 * v[1])])
hess = lambda v: np.array([[12 * (v[0] - 2)**2 + 2, -4], [-4, 8]])
v = np.array([0.0, 3.0])
print(f"k=0: x = {v}, f = {f(v):.6f}")
for k in range(1, 8):
    v = v - np.linalg.solve(hess(v), grad(v))
    print(f"k={k}: x = {np.round(v, 6)}, f = {f(v):.3e}")
print("true minimum at (2, 1) with f = 0")
