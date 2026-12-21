# Program 11.7: The wave equation u_tt = c^2 u_xx - a plucked string
import numpy as np

def string(courant, nx=50, periods=1.0, c=1.0):
    h = 1.0 / nx
    k = courant * h / c
    x = np.linspace(0, 1, nx + 1)
    u0 = np.where(x < 0.3, x / 0.3, (1 - x) / 0.7) * 0.05     # plucked at x = 0.3
    s = courant**2
    u1 = u0.copy()
    u1[1:-1] = u0[1:-1] + s / 2 * (u0[2:] - 2 * u0[1:-1] + u0[:-2])   # first step (zero velocity)
    steps = int(round(periods * 2.0 / k))                              # period = 2L/c
    for _ in range(steps - 1):
        u2 = np.zeros_like(u1)
        u2[1:-1] = 2 * u1[1:-1] - u0[1:-1] + s * (u1[2:] - 2 * u1[1:-1] + u1[:-2])
        u0, u1 = u1, u2
    return x, u1, np.where(x < 0.3, x / 0.3, (1 - x) / 0.7) * 0.05

for C in [1.0, 0.8, 1.05]:
    x, u, start = string(C)
    print(f"Courant number c k/h = {C:4.2f}: after one period, max |u - u(0)| = {np.max(np.abs(u - start)):.2e}")
