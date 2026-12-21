# Program 9.8: Monte Carlo integration - estimating pi with random points
import numpy as np

rng = np.random.default_rng(2024)
print("       N      estimate of pi     error")
for N in [100, 1_000, 10_000, 100_000, 1_000_000]:
    x, y = rng.random(N), rng.random(N)
    inside = np.count_nonzero(x * x + y * y <= 1.0)
    est = 4 * inside / N
    print(f"{N:8d}   {est:14.6f}   {abs(est - np.pi):9.2e}")
print("Error falls roughly like 1/sqrt(N): 100 times more points, 10 times smaller error.")
