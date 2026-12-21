# Program 11.11: An insulated end - a Neumann boundary condition with a ghost point
# u_t = u_xx on [0, 1], u(0, t) = 0, u_x(1, t) = 0 (insulated), u(x, 0) = sin(pi x / 2)
# Exact: u = exp(-pi^2 t / 4) sin(pi x / 2)
import numpy as np

nx, r, t_end = 20, 0.4, 0.5
h = 1 / nx; k = r * h * h; steps = int(round(t_end / k))
x = np.linspace(0, 1, nx + 1)
u = np.sin(np.pi * x / 2)
for _ in range(steps):
    new = u.copy()
    new[1:-1] = u[1:-1] + r * (u[2:] - 2 * u[1:-1] + u[:-2])
    new[-1] = u[-1] + r * (2 * u[-2] - 2 * u[-1])     # ghost point u_(n+1) = u_(n-1)
    new[0] = 0.0
    u = new
exact = np.exp(-np.pi**2 * steps * k / 4) * np.sin(np.pi * x / 2)
print(f"u(1, {steps * k:.3f}) = {u[-1]:.6f}, exact = {exact[-1]:.6f}, max error = {np.max(np.abs(u - exact)):.2e}")
