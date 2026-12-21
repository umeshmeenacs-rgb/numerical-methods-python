# Program 9.2: Smaller h is not always better - truncation against round-off
import math

f, x, exact = math.sin, 1.0, math.cos(1.0)
print("      h        forward error    central error")
for k in range(1, 15):
    h = 10.0 ** (-k)
    fwd = (f(x + h) - f(x)) / h
    cen = (f(x + h) - f(x - h)) / (2 * h)
    print(f"{h:9.0e}   {abs(fwd - exact):14.3e}   {abs(cen - exact):13.3e}")
