# Program 5.8: Jacobi and Gauss-Seidel for a 2x2 system, step by step
#   4x - y = 2,   x + 3y = 7       (solution x = 13/13 = 1, y = 2)
import numpy as np

def jacobi_step(x, y):
    return (2 + y) / 4, (7 - x) / 3

def gs_step(x, y):
    x_new = (2 + y) / 4
    return x_new, (7 - x_new) / 3

for name, step in [("Jacobi", jacobi_step), ("Gauss-Seidel", gs_step)]:
    x, y = 0.0, 0.0
    print(f"{name}:")
    for k in range(1, 7):
        x, y = step(x, y)
        print(f"  k={k}: x = {x:.6f}, y = {y:.6f}, error = {max(abs(x - 1), abs(y - 2)):.2e}")
