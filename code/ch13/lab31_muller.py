# Lab 31: Muller's method for x^3 + 2x^2 + 10x - 20 = 0 (Leonardo of Pisa's equation)
import cmath
f = lambda x: x**3 + 2*x**2 + 10*x - 20
x0, x1, x2 = 0.0, 1.0, 2.0
for k in range(1, 30):
    h1, h2 = x1 - x0, x2 - x1
    d1, d2 = (f(x1) - f(x0)) / h1, (f(x2) - f(x1)) / h2
    a = (d2 - d1) / (h2 + h1); b = a * h2 + d2; c = f(x2)
    disc = cmath.sqrt(b * b - 4 * a * c)
    den = b + disc if abs(b + disc) > abs(b - disc) else b - disc
    x3 = x2 - 2 * c / den
    if abs(x3 - x2) < 1e-12: break
    x0, x1, x2 = x1, x2, x3
print(f"root = {x3.real:.10f} after {k} iterations")
