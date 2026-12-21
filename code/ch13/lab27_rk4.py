# Lab 27: RK4 for y' = x + y^2, y(0) = 1, h = 0.1
f = lambda x, y: x + y * y
x, y = 0.0, 1.0
for i in range(2):
    k1 = f(x, y); k2 = f(x + .05, y + .05 * k1); k3 = f(x + .05, y + .05 * k2); k4 = f(x + .1, y + .1 * k3)
    y += 0.1 / 6 * (k1 + 2 * k2 + 2 * k3 + k4); x += 0.1
    print(f"y({x:.1f}) = {y:.6f}")
