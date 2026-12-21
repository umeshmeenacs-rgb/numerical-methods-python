# Program 10.8: Stiff equations - explicit methods need tiny steps
# y' = -1000 (y - cos t), y(0) = 0. The solution quickly settles close to cos t.
import numpy as np
from scipy.integrate import solve_ivp

f = lambda t, y: -1000 * (y - np.cos(t))
for h in [0.0019, 0.0021]:
    t, y = 0.0, 0.0
    for _ in range(int(round(1 / h))):
        y = y + h * f(t, y); t += h
    print(f"Explicit Euler, h = {h}: y(1) = {y:.6g}   (cos 1 = {np.cos(1):.6f})")

# Implicit (backward) Euler: y_new = y + h f(t_new, y_new), solved exactly here
h, t, y = 0.1, 0.0, 0.0
for _ in range(10):
    t += h
    y = (y + 1000 * h * np.cos(t)) / (1 + 1000 * h)
print(f"Implicit Euler, h = 0.1 : y(1) = {y:.6f}")

for method in ["RK45", "Radau"]:
    sol = solve_ivp(f, [0, 1], [0.0], method=method, rtol=1e-6)
    print(f"solve_ivp {method:5s}: y(1) = {sol.y[0, -1]:.6f}, function evaluations = {sol.nfev}")
