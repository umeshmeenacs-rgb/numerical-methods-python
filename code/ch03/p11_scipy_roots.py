# Program 3.11: Root finding with SciPy and NumPy
import numpy as np
from scipy import optimize

f = lambda x: x**3 - 2*x - 5
df = lambda x: 3*x**2 - 2

r1 = optimize.bisect(f, 2, 3, xtol=1e-12)
r2 = optimize.brentq(f, 2, 3, xtol=1e-12)
r3 = optimize.newton(f, 2.0, fprime=df)
r4 = optimize.newton(f, 2.0)                     # no derivative: secant method
sol = optimize.root_scalar(f, bracket=[2, 3], method="brentq")
print("bisect  :", r1)
print("brentq  :", r2)
print("newton  :", r3)
print("secant  :", r4)
print("root_scalar:", sol.root, "| function calls:", sol.function_calls)
print("np.roots:", np.roots([1, 0, -2, -5]))
