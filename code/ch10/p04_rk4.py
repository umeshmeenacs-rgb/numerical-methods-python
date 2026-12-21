# Program 10.4: The classical fourth-order Runge-Kutta method
import math

f = lambda x, y: x + y
exact = lambda x: 2 * math.exp(x) - x - 1

def rk4_step(f, x, y, h, show=False):
    k1 = f(x, y)
    k2 = f(x + h / 2, y + h / 2 * k1)
    k3 = f(x + h / 2, y + h / 2 * k2)
    k4 = f(x + h, y + h * k3)
    if show:
        print(f"k1 = {k1:.6f}, k2 = {k2:.6f}, k3 = {k3:.6f}, k4 = {k4:.6f}")
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)

x, y, h = 0.0, 1.0, 0.1
print("First step by hand:")
y = rk4_step(f, x, y, h, show=True)
print(f"y(0.1) = {y:.8f}, exact = {exact(0.1):.8f}\n")
for k in range(1, 4):
    x = round(x + h, 10)
    y = rk4_step(f, x, y, h)
    print(f"y({x + h:.1f}) = {y:.8f}, exact = {exact(x + h):.8f}, error = {abs(y - exact(x + h)):.1e}")
