# Program 12.5: Linear programming - a small production plan
# A workshop makes chairs (x) and tables (y).
#   profit:          maximise 400 x + 700 y   (rupees)
#   carpentry hours: 2 x + 4 y <= 100
#   painting hours:  1 x + 1 y <= 35
#   wood (units):    3 x + 5 y <= 150
import numpy as np
from itertools import combinations
from scipy.optimize import linprog

c = np.array([400., 700.])
A = np.array([[2., 4.], [1., 1.], [3., 5.]])
b = np.array([100., 35., 150.])

# Graphical method in code: check every corner of the feasible region
lines = list(A) + [np.array([1., 0.]), np.array([0., 1.])]
rhs = list(b) + [0., 0.]
corners = []
for i, j in combinations(range(len(lines)), 2):
    M = np.array([lines[i], lines[j]])
    if abs(np.linalg.det(M)) < 1e-12:
        continue
    p = np.linalg.solve(M, [rhs[i], rhs[j]])
    if np.all(A @ p <= b + 1e-9) and np.all(p >= -1e-9):
        corners.append(p)
print(" corner (x, y)      profit")
for p in sorted(corners, key=lambda q: (q[0], q[1])):
    print(f"({p[0]:6.2f}, {p[1]:6.2f})   {c @ p:8.0f}")

res = linprog(-c, A_ub=A, b_ub=b, bounds=[(0, None), (0, None)], method="highs")
print(f"\nlinprog: make {res.x[0]:.0f} chairs and {res.x[1]:.0f} tables, profit Rs {-res.fun:,.0f}")
