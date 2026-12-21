# Lab 3: bisection for x^3 - x - 1 = 0 on [1, 2], 4 decimal places
f = lambda x: x**3 - x - 1
a, b, k = 1.0, 2.0, 0
while (b - a) / 2 >= 0.5e-4:
    c = (a + b) / 2; k += 1
    if f(a) * f(c) < 0: b = c
    else: a = c
print(f"root = {(a + b) / 2:.4f} after {k} iterations")
