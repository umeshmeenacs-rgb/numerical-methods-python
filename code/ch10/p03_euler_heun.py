# Program 10.3: Euler's method and the modified Euler (Heun) method
import math

f = lambda x, y: x + y
exact = lambda x: 2 * math.exp(x) - x - 1

def euler(f, x, y, h, n):
    out = [(x, y)]
    for _ in range(n):
        y = y + h * f(x, y)
        x = x + h
        out.append((x, y))
    return out

def heun(f, x, y, h, n):
    out = [(x, y)]
    for _ in range(n):
        k1 = f(x, y)
        y_pred = y + h * k1                   # predictor: an Euler step
        k2 = f(x + h, y_pred)                 # slope at the predicted point
        y = y + h / 2 * (k1 + k2)             # corrector: average slope
        x = x + h
        out.append((x, y))
    return out

h, n = 0.1, 4
E, H = euler(f, 0.0, 1.0, h, n), heun(f, 0.0, 1.0, h, n)
print("   x      Euler        Heun         exact")
for (x, ye), (_, yh) in zip(E, H):
    print(f"{x:4.1f}   {ye:.6f}   {yh:.6f}   {exact(x):.6f}")
