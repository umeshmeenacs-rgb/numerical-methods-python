# Program D.1: Estimating pi by throwing random darts at a square
import numpy as np

rng = np.random.default_rng(1)
print("        N     estimate of pi     error    error*sqrt(N)")
for N in [100, 1000, 10_000, 100_000, 1_000_000]:
    x, y = rng.random(N), rng.random(N)
    inside = np.count_nonzero(x**2 + y**2 <= 1)
    est = 4 * inside / N
    print(f"{N:9d}   {est:12.6f}   {abs(est - np.pi):9.6f}   {abs(est - np.pi) * np.sqrt(N):8.3f}")
print("The error falls like 1/sqrt(N): 100 times more darts give only 10 times more accuracy.")
