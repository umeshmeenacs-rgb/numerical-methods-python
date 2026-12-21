# Program 11.8: scipy.integrate.solve_bvp for y'' = 1.5 y^2, y(0) = 4, y(1) = 1
import numpy as np
from scipy.integrate import solve_bvp

fun = lambda x, u: np.vstack([u[1], 1.5 * u[0]**2])
bc = lambda ua, ub: np.array([ua[0] - 4, ub[0] - 1])
x = np.linspace(0, 1, 11)
guess = np.vstack([4 - 3 * x, -3 * np.ones_like(x)])     # straight line between the end values
sol = solve_bvp(fun, bc, x, guess, tol=1e-8)
print("Status:", sol.message)
for xi in [0.0, 0.5, 1.0]:
    print(f"y({xi}) = {sol.sol(xi)[0]:.8f}   exact {4 / (1 + xi)**2:.8f}")
print(f"y'(0) = {sol.sol(0.0)[1]:.8f}   exact -8")
