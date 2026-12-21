# Lab 30: Bender-Schmidt for the heat equation, and a linear program
import numpy as np
from scipy.optimize import linprog
x = np.linspace(0, 1, 5); u = np.sin(np.pi * x)
for n in range(2): u[1:-1] = 0.5 * (u[2:] + u[:-2])
print("u after two steps:", np.round(u, 4))
r = linprog([-3, -5], A_ub=[[1, 2], [1, 1], [0, 1]], b_ub=[20, 15, 8])
print(f"LP optimum x = {r.x[0]:.1f}, y = {r.x[1]:.1f}, value = {-r.fun:.1f}")
