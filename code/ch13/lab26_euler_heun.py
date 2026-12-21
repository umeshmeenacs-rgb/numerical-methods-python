# Lab 26: Euler and Heun for y' = y - x^2 + 1, y(0) = 0.5, h = 0.2
import numpy as np
f = lambda x, y: y - x * x + 1
xe, ye, yh = 0.0, 0.5, 0.5
for i in range(3):
    ye += 0.2 * f(xe, ye)
    k1 = f(xe, yh); k2 = f(xe + 0.2, yh + 0.2 * k1); yh += 0.1 * (k1 + k2)
    xe += 0.2
    print(f"x = {xe:.1f}: Euler {ye:.6f}, Heun {yh:.6f}, exact {(xe + 1)**2 - 0.5 * np.exp(xe):.6f}")
