# Program 1.13: More SymPy - limits, systems, matrices
import sympy as sp

x, y = sp.symbols("x y")
print("limit sin(x)/x as x->0       :", sp.limit(sp.sin(x) / x, x, 0))
print("Solve x + y = 5, x - y = 1     :", sp.solve([x + y - 5, x - y - 1], [x, y]))
M = sp.Matrix([[2, 1], [1, 2]])
print("Determinant, inverse of M     :", M.det(), M.inv())
print("Eigenvalues of M              :", M.eigenvals())
print("d^3/dx^3 of x^5               :", sp.diff(x**5, x, 3))
print("Definite integral of x e^-x on [0, oo):", sp.integrate(x * sp.exp(-x), (x, 0, sp.oo)))
