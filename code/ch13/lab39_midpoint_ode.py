# Lab 39: Midpoint (RK2) and RK4 for y' = y cos x, y(0) = 1 (exact y = exp(sin x)), h = 0.2
import math
f = lambda x, y: y * math.cos(x)
for name in ["midpoint", "RK4"]:
    x, y, h = 0.0, 1.0, 0.2
    for _ in range(5):
        if name == "midpoint":
            y = y + h * f(x + h/2, y + h/2 * f(x, y))
        else:
            k1 = f(x, y); k2 = f(x + h/2, y + h/2*k1); k3 = f(x + h/2, y + h/2*k2); k4 = f(x + h, y + h*k3)
            y = y + h/6 * (k1 + 2*k2 + 2*k3 + k4)
        x += h
    print(f"{name:8s}: y(1) = {y:.8f}, exact = {math.exp(math.sin(1)):.8f}")
