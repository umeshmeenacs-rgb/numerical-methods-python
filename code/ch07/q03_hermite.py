# Program 7.11: Hermite interpolation - matching values AND slopes
import numpy as np
from scipy.interpolate import CubicHermiteSpline

# f(x) = sin x with its derivative cos x at x = 0 and x = pi/2
x = np.array([0.0, np.pi / 2])
y, dy = np.sin(x), np.cos(x)
H = CubicHermiteSpline(x, y, dy)
for xp in [np.pi / 8, np.pi / 4, 3 * np.pi / 8]:
    print(f"x = {xp:.4f}: Hermite cubic = {float(H(xp)):.6f}, sin x = {np.sin(xp):.6f}")
# The same cubic by the formula H(x) = y0 h00 + h dy0 h10 + y1 h01 + h dy1 h11
t = (np.pi / 4 - x[0]) / (x[1] - x[0]); hh = x[1] - x[0]
h00 = 2*t**3 - 3*t**2 + 1; h10 = t**3 - 2*t**2 + t; h01 = -2*t**3 + 3*t**2; h11 = t**3 - t**2
print("By the basis formula at pi/4:", round(y[0]*h00 + hh*dy[0]*h10 + y[1]*h01 + hh*dy[1]*h11, 6))
