# Program 3.15: Aitken's delta-squared acceleration of a slowly converging iteration
import math

g = math.cos                          # x = cos x converges slowly (|g'| ~ 0.67)
r = 0.7390851332151607
x = [1.0]
for _ in range(10):
    x.append(g(x[-1]))
print(" k    plain x_k        error      Aitken x_k       error")
for k in range(8):
    a = x[k] - (x[k + 1] - x[k])**2 / (x[k + 2] - 2 * x[k + 1] + x[k])
    print(f"{k:2d}  {x[k]:.10f}  {abs(x[k] - r):9.2e}  {a:.10f}  {abs(a - r):9.2e}")

# Steffensen: restart the iteration from each Aitken value - quadratic convergence
y = 1.0
print("\nSteffensen's method:")
for k in range(1, 6):
    y1, y2 = g(y), g(g(y))
    den = y2 - 2 * y1 + y
    if den == 0:                      # already converged to machine precision
        break
    y = y - (y1 - y)**2 / den
    print(f"  k={k}: {y:.15f}  error {abs(y - r):.1e}")
