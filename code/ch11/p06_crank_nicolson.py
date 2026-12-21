# Program 11.6: Crank-Nicolson scheme for u_t = u_xx (stable for every r)
import numpy as np
from scipy.linalg import solve_banded

def crank_nicolson(r, nx=20, t_end=0.1):
    h = 1.0 / nx
    k = r * h * h
    steps = int(round(t_end / k))
    x = np.linspace(0, 1, nx + 1)
    u = np.sin(np.pi * x)
    m = nx - 1
    ab = np.zeros((3, m))
    ab[0, 1:] = -r / 2; ab[1, :] = 1 + r; ab[2, :-1] = -r / 2     # left-hand (implicit) matrix
    for _ in range(steps):
        rhs = (1 - r) * u[1:-1] + r / 2 * (u[2:] + u[:-2])         # right-hand (explicit) part
        u[1:-1] = solve_banded((1, 1), ab, rhs)
    return x, u, steps * k

for r in [0.5, 1.0, 4.0]:
    x, u, t = crank_nicolson(r)
    exact = np.exp(-np.pi**2 * t) * np.sin(np.pi * x)
    print(f"r = {r:3.1f}: steps of k = {r / 400:.5f}, u(0.5, {t:.2f}) = {u[10]:.6f}, "
          f"exact = {exact[10]:.6f}, max error = {np.max(np.abs(u - exact)):.1e}")
