# Program 10.6: Milne's and Adams-Bashforth-Moulton predictor-corrector methods
import math

f = lambda x, y: x + y
exact = lambda x: 2 * math.exp(x) - x - 1
h = 0.1

def rk4(x, y):
    k1 = f(x, y); k2 = f(x + h/2, y + h/2*k1); k3 = f(x + h/2, y + h/2*k2); k4 = f(x + h, y + h*k3)
    return y + h / 6 * (k1 + 2*k2 + 2*k3 + k4)

# Starting values y0..y3 from RK4
xs = [0.0, 0.1, 0.2, 0.3]
ys = [1.0]
for i in range(3):
    ys.append(rk4(xs[i], ys[i]))
fs = [f(x, y) for x, y in zip(xs, ys)]

# Milne: predictor y4 = y0 + 4h/3 (2f1 - f2 + 2f3); corrector y4 = y2 + h/3 (f2 + 4f3 + f4)
yp = ys[0] + 4 * h / 3 * (2 * fs[1] - fs[2] + 2 * fs[3])
yc = ys[2] + h / 3 * (fs[2] + 4 * fs[3] + f(0.4, yp))
print(f"Milne   at x=0.4: predictor {yp:.8f}, corrector {yc:.8f}, exact {exact(0.4):.8f}")

# Adams-Bashforth (predictor) and Adams-Moulton (corrector), fourth order
yp = ys[3] + h / 24 * (55 * fs[3] - 59 * fs[2] + 37 * fs[1] - 9 * fs[0])
yc = ys[3] + h / 24 * (9 * f(0.4, yp) + 19 * fs[3] - 5 * fs[2] + fs[1])
print(f"ABM     at x=0.4: predictor {yp:.8f}, corrector {yc:.8f}, exact {exact(0.4):.8f}")
