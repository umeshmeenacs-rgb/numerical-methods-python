# Program 9.4: Composite trapezoidal, Simpson 1/3, Simpson 3/8, Boole and Weddle rules
import math
import numpy as np

def trapezoidal(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h * (y[0] / 2 + y[1:-1].sum() + y[-1] / 2)

def simpson13(f, a, b, n):                      # n must be even
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h / 3 * (y[0] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum() + y[-1])

def simpson38(f, a, b, n):                      # n must be a multiple of 3
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    w = np.array([3 if i % 3 else 2 for i in range(n + 1)], float); w[0] = w[-1] = 1
    return 3 * h / 8 * (w * y).sum()

def boole(f, a, b, n):                          # n must be a multiple of 4
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    total = 0.0
    for i in range(0, n, 4):
        total += 7*y[i] + 32*y[i+1] + 12*y[i+2] + 32*y[i+3] + 7*y[i+4]
    return 2 * h / 45 * total

def weddle(f, a, b, n):                         # n must be a multiple of 6
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    total = 0.0
    for i in range(0, n, 6):
        total += y[i] + 5*y[i+1] + y[i+2] + 6*y[i+3] + y[i+4] + 5*y[i+5] + y[i+6]
    return 3 * h / 10 * total

f = lambda x: 1 / (1 + x**2)
exact = math.pi / 4
print("Integral of 1/(1+x^2) from 0 to 1 = pi/4 =", f"{exact:.10f}")
for name, rule, n in [("Trapezoidal", trapezoidal, 6), ("Simpson 1/3", simpson13, 6),
                      ("Simpson 3/8", simpson38, 6), ("Boole", boole, 12),
                      ("Weddle", weddle, 6)]:
    v = rule(f, 0, 1, n)
    print(f"{name:12s} n={n:2d}: {v:.10f}   error = {abs(v - exact):.2e}")
print(f"\nSo pi is about 4 x Simpson = {4 * simpson13(f, 0, 1, 6):.8f}")
