# Program 4.10: How the cost of solving A x = b grows with n
import time
import numpy as np

rng = np.random.default_rng(0)
print("    n     time (s)   time ratio (n doubled)")
prev = None
for n in [250, 500, 1000, 2000]:
    A = rng.standard_normal((n, n)); b = rng.standard_normal(n)
    t0 = time.perf_counter()
    for _ in range(3):
        np.linalg.solve(A, b)
    t = (time.perf_counter() - t0) / 3
    print(f"{n:6d}   {t:9.4f}   {'' if prev is None else f'{t / prev:6.1f}'}")
    prev = t
print("For large n the ratio approaches 8 = 2^3 (cost grows like n^3), although caching")
print("and multithreading make small sizes faster than the n^3 law predicts.")
