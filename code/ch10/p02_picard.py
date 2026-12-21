# Program 10.2: Picard's method of successive approximations for y' = x + y, y(0) = 1
import sympy as sp

x, t = sp.symbols("x t")
y = sp.Integer(1)                           # y_0(x) = 1
for k in range(1, 5):
    y = 1 + sp.integrate((t + y.subs(x, t)), (t, 0, x))
    print(f"y_{k}(x) = {sp.expand(y)}")
exact = 2 * sp.exp(x) - x - 1
print("Exact series:", sp.series(exact, x, 0, 6))
print(f"y_4(0.2) = {float(y.subs(x, 0.2)):.8f},  exact = {float(exact.subs(x, 0.2)):.8f}")
