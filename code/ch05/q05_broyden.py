# Program 5.12: Broyden's method - Newton without computing the Jacobian each step
import numpy as np

def F(v):
    x, y = v
    return np.array([x**2 + y**2 - 4, x*y - 1])

v = np.array([2.0, 0.5])
B = np.array([[4.0, 1.0], [0.5, 2.0]])      # Jacobian at the start, computed once
Fv = F(v)
for k in range(1, 12):
    s = np.linalg.solve(B, -Fv)
    v_new = v + s
    F_new = F(v_new)
    y = F_new - Fv
    B = B + np.outer(y - B @ s, s) / (s @ s)  # rank-one update of the Jacobian estimate
    v, Fv = v_new, F_new
    print(f"k={k:2d}: x = {v[0]:.12f}, y = {v[1]:.12f}, |F| = {np.linalg.norm(Fv):.1e}")
    if np.linalg.norm(s) < 1e-12:
        break
