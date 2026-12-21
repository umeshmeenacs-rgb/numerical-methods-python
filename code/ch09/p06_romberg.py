# Program 9.6: Romberg integration (Richardson extrapolation of the trapezoidal rule)
import math
import numpy as np

def romberg(f, a, b, levels):
    R = np.zeros((levels, levels))
    h = b - a
    R[0, 0] = h / 2 * (f(a) + f(b))
    for i in range(1, levels):
        h /= 2
        new_points = a + h * np.arange(1, 2**i, 2)          # only the new midpoints
        R[i, 0] = R[i - 1, 0] / 2 + h * f(new_points).sum()
        for k in range(1, i + 1):
            R[i, k] = R[i, k - 1] + (R[i, k - 1] - R[i - 1, k - 1]) / (4**k - 1)
    return R

R = romberg(lambda x: 1 / (1 + x**2), 0.0, 1.0, 5)
np.set_printoptions(precision=10, suppress=True)
for i in range(5):
    print("  ".join(f"{R[i, k]:.10f}" for k in range(i + 1)))
print(f"pi/4          = {math.pi / 4:.10f}")
print(f"Romberg error = {abs(R[4, 4] - math.pi / 4):.1e} using only 17 function values")
