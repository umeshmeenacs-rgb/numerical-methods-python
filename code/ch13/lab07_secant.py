# Lab 7: secant method for x tan x = 1, starting 0.5 and 1.0
import math
f = lambda x: x * math.tan(x) - 1
x0, x1 = 0.5, 1.0
for k in range(1, 50):
    x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
    if abs(x2 - x1) < 1e-8: break
    x0, x1 = x1, x2
print(f"root = {x2:.6f} after {k} iterations")
