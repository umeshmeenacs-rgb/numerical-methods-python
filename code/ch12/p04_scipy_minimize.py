# Program 12.4: Nelder-Mead, BFGS and Newton-CG on the Rosenbrock function
import numpy as np
from scipy.optimize import minimize, rosen, rosen_der, rosen_hess

x0 = np.array([-1.2, 1.0])
for method, kw in [("Nelder-Mead", {}), ("BFGS", {"jac": rosen_der}),
                   ("Newton-CG", {"jac": rosen_der, "hess": rosen_hess})]:
    r = minimize(rosen, x0, method=method, tol=1e-10, **kw)
    print(f"{method:12s}: x = {np.round(r.x, 6)}, f = {r.fun:.2e}, "
          f"function evaluations = {r.nfev}, iterations = {r.nit}")
print("True minimum: (1, 1) with f = 0")
