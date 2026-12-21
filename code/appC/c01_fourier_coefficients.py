# Program C.1: Fourier coefficients of a square wave computed numerically
# f(x) = 1 on (0, pi), -1 on (pi, 2 pi). Exact: b_n = 4/(n pi) for odd n, all other coefficients 0.
import numpy as np

N = 2000
x = np.linspace(0, 2 * np.pi, N, endpoint=False)
f = np.where(x < np.pi, 1.0, -1.0)
f[0] = f[N // 2] = 0.0                      # value at a jump = average of the two sides
print(" n      a_n (numerical)   b_n (numerical)   b_n exact")
for n in range(1, 8):
    a = 2 / N * np.sum(f * np.cos(n * x))      # trapezoidal rule for a periodic function
    b = 2 / N * np.sum(f * np.sin(n * x))
    exact = 4 / (n * np.pi) if n % 2 else 0.0
    print(f"{n:2d}   {a:15.6f}   {b:15.6f}   {exact:9.6f}")
