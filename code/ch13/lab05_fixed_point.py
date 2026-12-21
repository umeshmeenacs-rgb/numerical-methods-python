# Lab 5: fixed-point iteration for x = cos x
import math
x = 1.0
for k in range(1, 200):
    x_new = math.cos(x)
    if abs(x_new - x) < 1e-6: break
    x = x_new
print(f"root = {x_new:.6f} after {k} iterations, |g'(root)| = {abs(math.sin(x_new)):.4f}")
