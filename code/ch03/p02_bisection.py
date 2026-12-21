# Program 3.2: The bisection method
import math

def bisection(f, a, b, tol=1e-6, max_iter=100, show=True):
    """Find a root of f in [a, b], where f(a) and f(b) have opposite signs."""
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs")
    if show:
        print(f"{'k':>3} {'a':>11} {'b':>11} {'c':>11} {'f(c)':>12}")
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        if show:
            print(f"{k:3d} {a:11.7f} {b:11.7f} {c:11.7f} {fc:12.4e}")
        if fc == 0 or (b - a) / 2 < tol:
            return c, k
        if fa * fc < 0:          # root lies in [a, c]
            b, fb = c, fc
        else:                    # root lies in [c, b]
            a, fa = c, fc
    return (a + b) / 2, max_iter

f = lambda x: x**3 - 2*x - 5
root, k = bisection(f, 2, 3, tol=1e-4)
print(f"\nRoot = {root:.6f} after {k} iterations, f(root) = {f(root):.2e}")

# Number of iterations needed in advance: (b - a)/2^n < tol
a, b, tol = 2, 3, 1e-6
n = math.ceil(math.log2((b - a) / tol))
print(f"For tol = 1e-6 on [2, 3] we need n >= log2((b-a)/tol) = {n} halvings")
root, k = bisection(f, a, b, tol=tol, show=False)
print(f"Bisection used {k} iterations: root = {root:.7f}")
