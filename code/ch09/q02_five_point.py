# Program 9.13: The five-point central difference formula (order 4)
import math

f, x, exact = math.sin, 1.0, math.cos(1.0)
print("     h      3-point error     5-point error")
for h in [0.4, 0.2, 0.1, 0.05]:
    d3 = (f(x + h) - f(x - h)) / (2 * h)
    d5 = (-f(x + 2*h) + 8*f(x + h) - 8*f(x - h) + f(x - 2*h)) / (12 * h)
    print(f"{h:6.2f}   {abs(d3 - exact):14.3e}   {abs(d5 - exact):14.3e}")
