# Case study 3: Forces in a simple roof truss (method of joints -> a linear system)
# Joints: A (0,0) pinned, B (4,0) on a roller, C (2,2) at the top; 10 kN load hangs at C.
# Unknowns: member forces F_AB, F_AC, F_BC (tension positive) and reactions Ax, Ay, By.
import numpy as np

A_, B_, C_ = np.array([0., 0.]), np.array([4., 0.]), np.array([2., 2.])
u = lambda P, Q: (Q - P) / np.linalg.norm(Q - P)       # unit vector from P to Q
rows, rhs = [], []
#            F_AB          F_AC          F_BC       Ax Ay By
eqA = np.column_stack([u(A_, B_), u(A_, C_), [0, 0], [1, 0], [0, 1], [0, 0]])
eqB = np.column_stack([u(B_, A_), [0, 0], u(B_, C_), [0, 0], [0, 0], [0, 1]])
eqC = np.column_stack([[0, 0], u(C_, A_), u(C_, B_), [0, 0], [0, 0], [0, 0]])
M = np.vstack([eqA, eqB, eqC])
load = np.array([0, 0, 0, 0, 0, 10.0])                  # equilibrium: sum of forces + load = 0 -> move load to rhs
F = np.linalg.solve(M, load)
names = ["F_AB", "F_AC", "F_BC", "Ax", "Ay", "By"]
for n, v in zip(names, F):
    kind = "" if n[0] != "F" else ("tension" if v > 0 else "compression")
    print(f"{n:5s} = {v:8.4f} kN  {kind}")
print(f"condition number of the system: {np.linalg.cond(M):.2f}")
