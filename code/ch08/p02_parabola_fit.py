# Program 8.2: Fitting a parabola y = a + b x + c x^2 by least squares
import numpy as np

x = np.array([0., 1., 2., 3., 4.])
y = np.array([1.0, 1.8, 3.3, 4.5, 6.3])
S = lambda k: (x**k).sum()
T = lambda k: (x**k * y).sum()
N = np.array([[len(x), S(1), S(2)],
              [S(1),   S(2), S(3)],
              [S(2),   S(3), S(4)]])
r = np.array([T(0), T(1), T(2)])
print("Normal equations matrix:\n", N)
print("Right-hand side:", r)
a, b, c = np.linalg.solve(N, r)
print(f"Best parabola: y = {a:.5f} + {b:.5f} x + {c:.5f} x^2")
print("np.polyfit agrees:", np.round(np.polyfit(x, y, 2)[::-1], 5))
