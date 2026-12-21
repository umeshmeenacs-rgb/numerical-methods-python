# Program 2.5: Loss of significance and how to avoid it
import math

# (a) Roots of x^2 - 1e8 x + 1 = 0. True small root is about 1e-8.
a, b, c = 1.0, -1e8, 1.0
d = math.sqrt(b * b - 4 * a * c)
x1 = (-b + d) / (2 * a)
x2_naive = (-b - d) / (2 * a)            # subtracts two nearly equal numbers
x2_stable = (2 * c) / (-b + d)           # same root, rearranged: no cancellation
print("Large root           :", x1)
print("Small root (naive)   :", x2_naive)
print("Small root (stable)  :", x2_stable)
print("Check x1*x2 = c/a = 1 :", x1 * x2_naive, "vs", x1 * x2_stable)

# (b) f(x) = (1 - cos x)/x^2 should be close to 0.5 for small x
print("\n      x        naive formula     stable formula 2 sin^2(x/2)/x^2")
for x in [1e-1, 1e-3, 1e-5, 1e-7, 1e-8]:
    naive = (1 - math.cos(x)) / x**2
    stable = 2 * math.sin(x / 2) ** 2 / x**2
    print(f"{x:8.0e}   {naive:16.12f}   {stable:16.12f}")
