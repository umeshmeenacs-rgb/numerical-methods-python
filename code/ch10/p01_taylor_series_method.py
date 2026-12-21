# Program 10.1: Taylor series method for y' = x + y, y(0) = 1
# Differentiating the equation: y'' = 1 + y', y''' = y'', y'''' = y'''.
import math

exact = lambda x: 2 * math.exp(x) - x - 1
x0, y0 = 0.0, 1.0
d1 = x0 + y0          # y'(0)   = 1
d2 = 1 + d1           # y''(0)  = 2
d3 = d2               # y'''(0) = 2
d4 = d3               # y''''(0)= 2
print(f"y'(0) = {d1}, y''(0) = {d2}, y'''(0) = {d3}, y''''(0) = {d4}")
for x in [0.1, 0.2]:
    h = x - x0
    y = y0 + h * d1 + h**2 / 2 * d2 + h**3 / 6 * d3 + h**4 / 24 * d4
    print(f"y({x}) ~ {y:.8f}   exact {exact(x):.8f}   error {abs(y - exact(x)):.1e}")
