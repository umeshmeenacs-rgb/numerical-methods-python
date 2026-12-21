# Program 3.16: Halley's method - cubic convergence using f''
f = lambda x: x**3 - 2*x - 5
df = lambda x: 3*x**2 - 2
d2f = lambda x: 6*x
r = 2.0945514815423265
xn = xh = 3.0
print(" k     Newton error     Halley error")
for k in range(1, 6):
    xn = xn - f(xn) / df(xn)
    xh = xh - 2 * f(xh) * df(xh) / (2 * df(xh)**2 - f(xh) * d2f(xh))
    print(f"{k:2d}   {abs(xn - r):13.3e}   {abs(xh - r):13.3e}")
