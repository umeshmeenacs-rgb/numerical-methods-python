# Program 10.13: One RK4 step for a system, shown in full
#   y'' + y = 0, y(0) = 1, y'(0) = 0  ->  y' = v, v' = -y    (exact y = cos t)
import numpy as np

F = lambda t, u: np.array([u[1], -u[0]])
t, u, h = 0.0, np.array([1.0, 0.0]), 0.2
k1 = F(t, u); k2 = F(t + h/2, u + h/2*k1); k3 = F(t + h/2, u + h/2*k2); k4 = F(t + h, u + h*k3)
for name, k in zip(["k1", "k2", "k3", "k4"], [k1, k2, k3, k4]):
    print(f"{name} = {np.round(k, 6)}")
u1 = u + h/6*(k1 + 2*k2 + 2*k3 + k4)
print(f"y(0.2) = {u1[0]:.8f} (cos 0.2 = {np.cos(0.2):.8f}),  v(0.2) = {u1[1]:.8f} (-sin 0.2 = {-np.sin(0.2):.8f})")
