# Program 10.5: Order of accuracy - error at x = 1 as h is halved
import math

f = lambda x, y: x + y
exact = 2 * math.e - 2

def solve(method, h):
    n = round(1 / h); x, y = 0.0, 1.0
    for _ in range(n):
        if method == "Euler":
            y = y + h * f(x, y)
        elif method == "Heun":
            k1 = f(x, y); k2 = f(x + h, y + h * k1); y = y + h / 2 * (k1 + k2)
        else:
            k1 = f(x, y); k2 = f(x + h/2, y + h/2*k1); k3 = f(x + h/2, y + h/2*k2); k4 = f(x + h, y + h*k3)
            y = y + h / 6 * (k1 + 2*k2 + 2*k3 + k4)
        x += h
    return abs(y - exact)

print("     h     Euler error  ratio   Heun error   ratio    RK4 error   ratio")
prev = {}
for h in [0.1, 0.05, 0.025, 0.0125]:
    row = f"{h:7.4f}"
    for m in ["Euler", "Heun", "RK4"]:
        e = solve(m, h)
        r = f"{prev[m] / e:6.2f}" if m in prev else "      "
        row += f"   {e:10.3e} {r}"
        prev[m] = e
    print(row)
print("Ratios ~2, ~4, ~16: orders 1, 2 and 4.")
