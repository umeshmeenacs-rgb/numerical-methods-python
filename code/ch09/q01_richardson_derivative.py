# Program 9.12: Richardson extrapolation for a derivative, f(x) = e^x at x = 1
import math

f, x, exact = math.exp, 1.0, math.e
D = lambda h: (f(x + h) - f(x - h)) / (2 * h)     # central difference, error ~ c h^2
h = 0.2
D1, D2 = D(h), D(h / 2)
R = (4 * D2 - D1) / 3                              # removes the h^2 term
print(f"D(0.2)  = {D1:.8f}  error {abs(D1 - exact):.2e}")
print(f"D(0.1)  = {D2:.8f}  error {abs(D2 - exact):.2e}")
print(f"(4 D(0.1) - D(0.2))/3 = {R:.8f}  error {abs(R - exact):.2e}")
