# Program 3.13: Worked examples - cube root of 17, x log10(x) = 1.2, x = exp(-x)
import math

def newton(f, df, x, tol=1e-12):
    for k in range(1, 50):
        x_new = x - f(x) / df(x)
        print(f"   x{k} = {x_new:.10f}")
        if abs(x_new - x) < tol:
            return x_new
        x = x_new

print("(a) cube root of 17, f(x) = x^3 - 17, x0 = 2.5")
newton(lambda x: x**3 - 17, lambda x: 3*x*x, 2.5)
print("    17 ** (1/3) =", 17 ** (1 / 3))
print("(b) x log10(x) - 1.2 = 0, x0 = 2.5")
newton(lambda x: x * math.log10(x) - 1.2, lambda x: math.log10(x) + 1 / math.log(10), 2.5)
print("(c) x = exp(-x) by fixed-point iteration from x0 = 0.5")
x = 0.5
for k in range(1, 9):
    x = math.exp(-x)
    print(f"   x{k} = {x:.6f}")
