# Program 11.12: The heat equation in two dimensions (explicit scheme)
# A square plate at 0 C has its centre heated to 100 C at t = 0; the edges are held at 0 C.
import numpy as np

m = 41; h = 1 / (m - 1); r = 0.2              # 2-D explicit scheme needs r <= 1/4
k = r * h * h
u = np.zeros((m, m)); u[m // 2 - 2:m // 2 + 3, m // 2 - 2:m // 2 + 3] = 100.0
for n in range(1, 2001):
    u[1:-1, 1:-1] += r * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1])
    if n in (50, 500, 2000):
        print(f"t = {n * k:.4f}: centre = {u[m // 2, m // 2]:7.3f} C, total heat = {u.sum() * h * h:.4f}")
