# Program 3.14: Muller's method - a parabola through three points (finds complex roots too)
import cmath

def muller(f, x0, x1, x2, tol=1e-12, max_iter=50):
    for k in range(1, max_iter + 1):
        h1, h2 = x1 - x0, x2 - x1
        d1, d2 = (f(x1) - f(x0)) / h1, (f(x2) - f(x1)) / h2
        a = (d2 - d1) / (h2 + h1)               # the parabola a(x-x2)^2 + b(x-x2) + c
        b = a * h2 + d2
        c = f(x2)
        disc = cmath.sqrt(b * b - 4 * a * c)
        den = b + disc if abs(b + disc) > abs(b - disc) else b - disc   # larger denominator
        x3 = x2 - 2 * c / den
        print(f"  k={k}: x = {x3.real:.10f} {x3.imag:+.10f}i")
        if abs(x3 - x2) < tol:
            return x3
        x0, x1, x2 = x1, x2, x3
    return x3

f = lambda x: x**3 - 2*x - 5
print("Real root from 1, 2, 3:")
muller(f, 1.0, 2.0, 3.0)
print("Complex root from -1, 0, 1:")
r = muller(f, -1.0, 0.0, 1.0)
print("Check f(root) =", abs(f(r)))
