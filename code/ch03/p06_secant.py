# Program 3.7: The secant method
def secant(f, x0, x1, tol=1e-10, max_iter=50):
    print(f"{'k':>3} {'x_k':>20} {'f(x_k)':>13}")
    print(f"{0:3d} {x0:20.15f} {f(x0):13.4e}")
    print(f"{1:3d} {x1:20.15f} {f(x1):13.4e}")
    for k in range(2, max_iter + 1):
        f0, f1 = f(x0), f(x1)
        if f1 == f0:
            raise ZeroDivisionError("f(x1) = f(x0): secant is horizontal")
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        print(f"{k:3d} {x2:20.15f} {f(x2):13.4e}")
        if abs(x2 - x1) < tol:
            return x2, k
        x0, x1 = x1, x2
    return x1, max_iter

f = lambda x: x**3 - 2*x - 5
root, k = secant(f, 2.0, 3.0)
print(f"Root = {root:.15f} after {k} iterates")
