# Lab 6: Newton-Raphson for x^3 - 5x + 3 = 0 starting from x0 = 0.5
f = lambda x: x**3 - 5*x + 3; df = lambda x: 3*x**2 - 5
x = 0.5
for k in range(1, 50):
    x_new = x - f(x) / df(x)
    if abs(x_new - x) < 1e-10: break
    x = x_new
print(f"root = {x_new:.10f} after {k} iterations")
