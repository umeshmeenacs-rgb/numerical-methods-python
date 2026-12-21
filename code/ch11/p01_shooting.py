# Program 11.1: The shooting method for a nonlinear boundary value problem
#   y'' = 1.5 y^2,  y(0) = 4,  y(1) = 1      (exact solution y = 4/(1+x)^2)
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def end_value(s):
    """Solve the IVP with y(0) = 4, y'(0) = s and return y(1)."""
    sol = solve_ivp(lambda x, u: [u[1], 1.5 * u[0]**2], [0, 1], [4.0, s], rtol=1e-10, atol=1e-12)
    return sol.y[0, -1]

for s in [-10, -8, -6]:
    print(f"slope s = {s:4d}: y(1) = {end_value(s):9.5f}")
miss = lambda s: end_value(s) - 1.0
s = brentq(miss, -10, -6, xtol=1e-12)          # root-finding on the slope (Chapter 3)
print(f"\nCorrect initial slope s = {s:.8f}  (exact y'(0) = -8)")
sol = solve_ivp(lambda x, u: [u[1], 1.5 * u[0]**2], [0, 1], [4.0, s],
                t_eval=[0.25, 0.5, 0.75], rtol=1e-10, atol=1e-12)
for x, y in zip(sol.t, sol.y[0]):
    print(f"y({x}) = {y:.6f}   exact {4 / (1 + x)**2:.6f}")
