# Program 3.3: Regula falsi (method of false position)
def regula_falsi(f, a, b, tol=1e-6, max_iter=100):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs")
    c_old = a
    print(f"{'k':>3} {'a':>11} {'b':>11} {'c':>12} {'f(c)':>12}")
    for k in range(1, max_iter + 1):
        c = (a * fb - b * fa) / (fb - fa)     # x-intercept of the chord
        fc = f(c)
        print(f"{k:3d} {a:11.7f} {b:11.7f} {c:12.8f} {fc:12.4e}")
        if abs(c - c_old) < tol or fc == 0:
            return c, k
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
        c_old = c
    return c, max_iter

f = lambda x: x**3 - 2*x - 5
root, k = regula_falsi(f, 2, 3)
print(f"\nRoot = {root:.8f} after {k} iterations")
