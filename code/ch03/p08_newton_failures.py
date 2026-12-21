# Program 3.6: When Newton's method fails
import math

def newton_steps(f, df, x0, n):
    x = x0
    out = [x]
    for _ in range(n):
        x = x - f(x) / df(x)
        out.append(x)
    return out

# (a) A cycle: f(x) = x^3 - 2x + 2 starting at x0 = 0 jumps 0, 1, 0, 1, ...
xs = newton_steps(lambda x: x**3 - 2*x + 2, lambda x: 3*x**2 - 2, 0.0, 6)
print("(a) cycle      :", [round(x, 4) for x in xs])

# (b) Divergence: f(x) = arctan(x), root 0, starting too far away at x0 = 1.5
xs = newton_steps(math.atan, lambda x: 1 / (1 + x*x), 1.5, 5)
print("(b) divergence :", [round(x, 2) for x in xs])
xs = newton_steps(math.atan, lambda x: 1 / (1 + x*x), 1.0, 5)
print("    from x0=1.0:", [f"{x:.2e}" for x in xs])

# (c) Zero derivative: f(x) = x^2 - 1 at x0 = 0 has f'(0) = 0
try:
    newton_steps(lambda x: x*x - 1, lambda x: 2*x, 0.0, 1)
except ZeroDivisionError:
    print("(c) f'(x0) = 0  : division by zero, the tangent never meets the axis")
