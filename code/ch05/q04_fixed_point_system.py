# Program 5.11: Fixed-point iteration for a nonlinear system
#   x = (x^2 + y^2 + 8)/10,   y = (x y^2 + x + 8)/10     (solution x = y = 1)
x, y = 0.0, 0.0
for k in range(1, 16):
    x, y = (x*x + y*y + 8) / 10, (x*y*y + x + 8) / 10
    if k <= 5 or k % 5 == 0:
        print(f"k={k:2d}: x = {x:.8f}, y = {y:.8f}")
