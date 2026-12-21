# Program 1.5: Exact (symbolic) mathematics with SymPy
import sympy as sp

x = sp.symbols("x")
f = sp.exp(x) * sp.sin(x)

print("f(x)          =", f)
print("f'(x)         =", sp.simplify(sp.diff(f, x)))
print("integral of f =", sp.simplify(sp.integrate(f, x)))
print("Taylor series =", sp.series(sp.exp(x), x, 0, 5))
print("Roots of x^2 - 2 =", sp.solve(x**2 - 2, x))

# Turn an exact formula into a fast numerical function
g = sp.lambdify(x, sp.diff(f, x), "numpy")
print("f'(1.0) numerically =", round(float(g(1.0)), 6))
