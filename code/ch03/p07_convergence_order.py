# Program 3.8: Measuring the order of convergence from the errors
import math

f = lambda x: x**3 - 2*x - 5
df = lambda x: 3*x**2 - 2
r = 2.0945514815423265          # the root, known to full precision

def bisect_iterates(a, b, n):
    xs = []
    for _ in range(n):
        c = (a + b) / 2
        xs.append(c)
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return xs

def newton_iterates(x, n):
    xs = []
    for _ in range(n):
        x = x - f(x) / df(x)
        xs.append(x)
    return xs

def secant_iterates(x0, x1, n):
    xs = []
    for _ in range(n):
        x0, x1 = x1, x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        xs.append(x1)
    return xs

b = bisect_iterates(2, 3, 8)
s_ = secant_iterates(2.0, 3.0, 8)
n = newton_iterates(3.0, 8)
print(" k   bisection error   secant error    Newton error")
for k in range(8):
    print(f"{k+1:2d}   {abs(b[k]-r):14.3e}   {abs(s_[k]-r):12.3e}   {abs(n[k]-r):12.3e}")

# Newton: e_(k+1) / e_k^2 should approach |f''(r) / (2 f'(r))|
e = [abs(x - r) for x in newton_iterates(3.0, 5)]
print("\nNewton e_(k+1)/e_k^2:", ", ".join(f"{e[k+1]/e[k]**2:.4f}" for k in range(3)))
print("Theory |f''(r)/(2f'(r))| =", round(abs(6*r / (2*(3*r*r - 2))), 4))
