# Program 12.8: Watching the Nelder-Mead simplex move
import numpy as np
from scipy.optimize import minimize

f = lambda v: (v[0] - 1)**2 + 4 * (v[1] - 2)**2
simplexes = []
r = minimize(f, [3.0, 0.5], method="Nelder-Mead", callback=lambda xk: simplexes.append(xk.copy()),
             options={"xatol": 1e-8, "fatol": 1e-10, "return_all": True})
for k in [0, 5, 10, 20, 30, len(simplexes) - 1]:
    print(f"iteration {k + 1:3d}: best point {np.round(simplexes[k], 6)}, f = {f(simplexes[k]):.2e}")
print("function evaluations:", r.nfev)
