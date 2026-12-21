# Program 12.2: Newton's method for minimisation: x <- x - f'(x)/f''(x)
f = lambda x: x**4 - 3 * x**3 + 2
df = lambda x: 4 * x**3 - 9 * x**2
d2f = lambda x: 12 * x**2 - 18 * x

x = 3.0
print(f"{'k':>3} {'x_k':>18} {'f(x_k)':>14} {'f_prime(x_k)':>14}")
for k in range(1, 8):
    x = x - df(x) / d2f(x)
    print(f"{k:3d} {x:18.14f} {f(x):14.8f} {df(x):14.2e}")
print("f''(2.25) =", d2f(2.25), "> 0, so x = 2.25 is a minimum")
