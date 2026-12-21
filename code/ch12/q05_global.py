# Program 12.13: Local versus global minima - the Rastrigin function
import numpy as np
from scipy.optimize import minimize, differential_evolution

f = lambda v: 20 + v[0]**2 + v[1]**2 - 10 * (np.cos(2 * np.pi * v[0]) + np.cos(2 * np.pi * v[1]))
for start in [(3.2, -2.1), (0.4, 0.6), (-4.6, 4.4)]:
    r = minimize(f, start, method="BFGS")
    print(f"BFGS from {start}: x = {np.round(r.x, 4)}, f = {r.fun:.4f}")
r = differential_evolution(f, [(-5.12, 5.12)] * 2, seed=1, tol=1e-10)
print(f"differential evolution: x = {np.round(r.x, 6)}, f = {r.fun:.2e} (global minimum at the origin)")
