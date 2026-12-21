# Lab 36: Hermite interpolation of ln x using values and slopes at x = 1 and x = 2
import math
x0, x1 = 1.0, 2.0; y0, y1 = math.log(x0), math.log(x1); d0, d1 = 1 / x0, 1 / x1; h = x1 - x0
def H(x):
    t = (x - x0) / h
    return (y0 * (2*t**3 - 3*t**2 + 1) + h * d0 * (t**3 - 2*t**2 + t)
            + y1 * (-2*t**3 + 3*t**2) + h * d1 * (t**3 - t**2))
for x in [1.25, 1.5, 1.75]:
    print(f"x = {x}: Hermite = {H(x):.6f}, ln x = {math.log(x):.6f}, error = {abs(H(x) - math.log(x)):.1e}")
