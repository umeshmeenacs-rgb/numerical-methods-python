# Program 10.12: The second-order Runge-Kutta family: Heun and the midpoint method
import math

f = lambda x, y: -2 * x * y * y          # exact solution y = 1/(1 + x^2)
exact = lambda x: 1 / (1 + x * x)
h = 0.2
for name in ["Heun", "midpoint"]:
    x, y = 0.0, 1.0
    for _ in range(5):
        k1 = f(x, y)
        if name == "Heun":
            k2 = f(x + h, y + h * k1); y = y + h / 2 * (k1 + k2)
        else:
            k2 = f(x + h / 2, y + h / 2 * k1); y = y + h * k2      # slope at the middle
        x += h
    print(f"{name:8s}: y(1.0) = {y:.6f}, error = {abs(y - exact(1.0)):.2e}")
