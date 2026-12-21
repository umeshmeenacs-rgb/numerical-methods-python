# Program 10.11: Local and global error of Euler's method for y' = y, y(0) = 1
import math

h, y, x = 0.2, 1.0, 0.0
print("  x     Euler y    exact e^x   global error   local error of this step")
for n in range(5):
    local = abs(y * math.exp(h) - y * (1 + h))       # error made in ONE step, starting on the computed curve
    y_new = y * (1 + h)
    x += h
    print(f"{x:4.1f}   {y_new:9.6f}   {math.exp(x):9.6f}   {abs(math.exp(x) - y_new):12.6f}   {local:12.6f}")
    y = y_new
