# Program 11.3: Deflection of a simply supported beam under uniform load
#   EI y'' = M(x) = (w x / 2)(L - x)   with y(0) = y(L) = 0   (sagging taken as negative)
import numpy as np
from scipy.linalg import solve_banded

L, w, E, I = 5.0, 10e3, 200e9, 8.0e-5        # m, N/m, Pa (steel), m^4
n = 100
h = L / n
x = np.linspace(0, L, n + 1)
rhs = -(w * x[1:-1] / 2) * (L - x[1:-1]) / (E * I) * h * h
ab = np.zeros((3, n - 1))
ab[0, 1:] = 1.0; ab[1, :] = -2.0; ab[2, :-1] = 1.0    # tridiagonal in banded storage
y = np.zeros(n + 1)
y[1:-1] = solve_banded((1, 1), ab, rhs)
i = np.argmax(np.abs(y))
print(f"Maximum deflection (finite differences) = {1000 * abs(y[i]):.4f} mm at x = {x[i]:.2f} m")
print(f"Beam theory formula 5 w L^4 / (384 E I)  = {1000 * 5 * w * L**4 / (384 * E * I):.4f} mm")
