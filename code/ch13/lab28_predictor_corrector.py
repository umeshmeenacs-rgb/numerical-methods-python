# Lab 28: Adams-Bashforth-Moulton for y' = x + y, y(0) = 1, h = 0.1 up to x = 0.6
import math
f = lambda x, y: x + y; h = 0.1
xs = [0.0]; ys = [1.0]
for i in range(3):
    x, y = xs[-1], ys[-1]
    k1 = f(x, y); k2 = f(x + h/2, y + h/2*k1); k3 = f(x + h/2, y + h/2*k2); k4 = f(x + h, y + h*k3)
    ys.append(y + h/6*(k1 + 2*k2 + 2*k3 + k4)); xs.append(round(x + h, 10))
while xs[-1] < 0.6 - 1e-9:
    F = [f(a, b) for a, b in zip(xs[-4:], ys[-4:])]
    yp = ys[-1] + h/24*(55*F[3] - 59*F[2] + 37*F[1] - 9*F[0])
    xn = round(xs[-1] + h, 10)
    yc = ys[-1] + h/24*(9*f(xn, yp) + 19*F[3] - 5*F[2] + F[1])
    xs.append(xn); ys.append(yc)
print(f"y(0.6) = {ys[-1]:.8f}, exact = {2*math.exp(0.6) - 1.6:.8f}")
