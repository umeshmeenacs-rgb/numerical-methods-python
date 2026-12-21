# Program 9.11: The midpoint rule compared with the trapezoidal rule
import math
import numpy as np

f, a, b, exact = (lambda x: np.exp(-x * x)), 0.0, 1.0, 0.7468241328124271
print("   n    midpoint error   trapezoid error   ratio")
for n in [2, 4, 8, 16]:
    h = (b - a) / n
    xm = a + h * (np.arange(n) + 0.5)
    M = h * f(xm).sum()
    x = np.linspace(a, b, n + 1); y = f(x)
    T = h * (y[0] / 2 + y[1:-1].sum() + y[-1] / 2)
    print(f"{n:4d}   {abs(M - exact):14.3e}   {abs(T - exact):15.3e}   {abs(T - exact) / abs(M - exact):5.2f}")
print("The midpoint error is about half the trapezoid error and of opposite sign,")
print("so (2M + T)/3 is Simpson's rule:", end=" ")
n = 4; h = 0.25; xm = h * (np.arange(n) + 0.5); x = np.linspace(0, 1, n + 1); y = f(x)
M = h * f(xm).sum(); T = h * (y[0] / 2 + y[1:-1].sum() + y[-1] / 2)
print(f"{(2 * M + T) / 3:.10f} (exact {exact:.10f})")
