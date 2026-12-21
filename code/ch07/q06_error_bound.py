# Program 7.12: Using the interpolation error formula
# Quadratic interpolation of ln x at 1, 2, 3 and its error at x = 1.5
import math

x0, x1, x2, xp = 1.0, 2.0, 3.0, 1.5
L = lambda xs, ys, t: sum(ys[i] * math.prod((t - xs[j]) / (xs[i] - xs[j]) for j in range(3) if j != i) for i in range(3))
p = L([x0, x1, x2], [math.log(x0), math.log(x1), math.log(x2)], xp)
node = abs((xp - x0) * (xp - x1) * (xp - x2))
bound = 2 / x0**3 / 6 * node          # |f'''| = 2/x^3 <= 2 on [1, 3]
print(f"P2(1.5) = {p:.6f}, ln 1.5 = {math.log(xp):.6f}, actual error = {abs(p - math.log(xp)):.6f}")
print(f"node polynomial |(x-1)(x-2)(x-3)| = {node}, error bound = {bound:.6f}")
