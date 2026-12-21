# Program 11.13: The wave equation by hand with C = 1: u(i, n+1) = u(i-1, n) + u(i+1, n) - u(i, n-1)
import numpy as np

x = np.linspace(0, 1, 5)
u0 = np.sin(np.pi * x)                      # initial shape, zero initial velocity
u1 = u0.copy(); u1[1:-1] = 0.5 * (u0[:-2] + u0[2:])
rows = [u0, u1]
for n in range(3):
    new = np.zeros(5); new[1:-1] = rows[-1][:-2] + rows[-1][2:] - rows[-2][1:-1]
    rows.append(new)
print("  t      " + "   ".join(f"x={v:.2f}" for v in x))
for n, row in enumerate(rows):
    print(f"{0.25 * n:4.2f}  " + "  ".join(f"{v:8.4f}" for v in row))
print("exact at t = 0.5: u = sin(pi x) cos(pi t) =", np.round(np.sin(np.pi * x) * np.cos(np.pi * 0.5), 4))
