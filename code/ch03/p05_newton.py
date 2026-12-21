# Program 3.5: The Newton-Raphson method
def newton(f, df, x0, tol=1e-10, max_iter=50, show=True):
    x = x0
    if show:
        print(f"{'k':>3} {'x_k':>20} {'f(x_k)':>13} {'|x_k - x_(k-1)|':>17}")
        print(f"{0:3d} {x:20.15f} {f(x):13.4e}")
    for k in range(1, max_iter + 1):
        d = df(x)
        if d == 0:
            raise ZeroDivisionError("f'(x) = 0: Newton step undefined")
        x_new = x - f(x) / d
        if show:
            print(f"{k:3d} {x_new:20.15f} {f(x_new):13.4e} {abs(x_new - x):17.3e}")
        if abs(x_new - x) < tol:
            return x_new, k
        x = x_new
    return x, max_iter

f = lambda x: x**3 - 2*x - 5
df = lambda x: 3*x**2 - 2
root, k = newton(f, df, 2.0)
print(f"Root = {root:.15f} in {k} iterations\n")

# How a calculator can find sqrt(2): Newton on f(x) = x^2 - 2 gives x <- (x + 2/x)/2
print("Square root of 2 by Newton's method (Babylonian method):")
root, k = newton(lambda x: x*x - 2, lambda x: 2*x, 1.0)
print(f"sqrt(2) = {root:.15f}")
