# Program 11.5: Heat equation u_t = u_xx by the explicit (FTCS) scheme
# Rod of length 1, ends at 0, initial temperature sin(pi x). Exact: exp(-pi^2 t) sin(pi x)
import numpy as np

def ftcs(r, nx=20, t_end=0.5):
    h = 1.0 / nx
    k = r * h * h
    steps = int(round(t_end / k))
    x = np.linspace(0, 1, nx + 1)
    u = np.sin(np.pi * x)
    for _ in range(steps):
        u[1:-1] = u[1:-1] + r * (u[2:] - 2 * u[1:-1] + u[:-2])
    return x, u, steps * k

for r in [0.25, 0.5, 0.6]:
    x, u, t = ftcs(r)
    exact = np.exp(-np.pi**2 * t) * np.sin(np.pi * x)
    print(f"r = k/h^2 = {r:4.2f}: u(0.5, {t:.3f}) = {u[10]:12.4e}, exact = {exact[10]:.4e}, "
          f"max error = {np.max(np.abs(u - exact)):.2e}")
print("The explicit scheme is stable only for r <= 1/2.")
