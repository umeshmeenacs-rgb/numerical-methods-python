# Program 10.15: Adaptive step size - small steps where the solution changes fast
import numpy as np
from scipy.integrate import solve_ivp

# A short burst of heating near t = 5:  y' = -y + 40 exp(-((t - 5)/0.3)^2),  y(0) = 0
f = lambda t, y: -y + 40 * np.exp(-((t - 5) / 0.3)**2)
sol = solve_ivp(f, [0, 10], [0.0], method="RK45", rtol=1e-8, atol=1e-10)
h = np.diff(sol.t)
print(f"steps taken: {len(h)}")
mid = 0.5 * (sol.t[1:] + sol.t[:-1])
burst = (mid > 4) & (mid < 6)
print(f"average step inside the burst (4 < t < 6): {h[burst].mean():.4f} ({burst.sum()} steps)")
print(f"average step after it      (6 < t < 10): {h[mid > 6].mean():.4f} ({(mid > 6).sum()} steps)")
print(f"peak value of y = {sol.y[0].max():.4f} at t = {sol.t[np.argmax(sol.y[0])]:.2f}")
