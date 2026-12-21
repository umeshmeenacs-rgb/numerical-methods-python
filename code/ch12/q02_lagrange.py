# Program 12.9: Lagrange multipliers with SymPy - the cheapest can, exactly
import sympy as sp

r, h, lam = sp.symbols("r h lambda", positive=True)
A = 2 * sp.pi * r**2 + 2 * sp.pi * r * h          # area to minimise
g = sp.pi * r**2 * h - 1000                       # volume constraint = 0
Lg = A - lam * g
sol = sp.solve([sp.diff(Lg, r), sp.diff(Lg, h), g], [r, h, lam], dict=True)[0]
print("r =", sp.nsimplify(sol[r]), "=", round(float(sol[r]), 4))
print("h =", round(float(sol[h]), 4), "  h / r =", sp.simplify(sol[h] / sol[r]))
print("lambda =", round(float(sol[lam]), 4))
