# Program 11.9: Liebmann's iteration for Laplace's equation on a 4x4 grid (2x2 interior points)
# Boundary: the top edge is at 100, the other three edges at 0.
#      100  100  100  100
#       0   u1   u2   0
#       0   u3   u4   0
#       0    0    0   0
import numpy as np

top = 100.0
# Rough starting values: average of the nearest boundary values
u1 = u2 = 0.25 * (0 + 100 + 100 + 0)
u3 = u4 = 0.25 * (0 + 0 + 0 + 0)
print(" k      u1         u2         u3         u4")
print(f"{0:2d}  {u1:9.4f}  {u2:9.4f}  {u3:9.4f}  {u4:9.4f}")
for k in range(1, 9):
    u1 = 0.25 * (top + 0 + u2 + u3)        # standard five-point formula, Gauss-Seidel order
    u2 = 0.25 * (top + u1 + 0 + u4)
    u3 = 0.25 * (u1 + 0 + u4 + 0)
    u4 = 0.25 * (u2 + u3 + 0 + 0)
    print(f"{k:2d}  {u1:9.4f}  {u2:9.4f}  {u3:9.4f}  {u4:9.4f}")
A = np.array([[4, -1, -1, 0], [-1, 4, 0, -1], [-1, 0, 4, -1], [0, -1, -1, 4.]])
print("exact solution of the 4 equations:", np.round(np.linalg.solve(A, [100, 100, 0, 0]), 4))
