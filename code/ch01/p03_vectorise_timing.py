# Program 1.3: Why vectorise? A Python loop against a NumPy operation
import time
import numpy as np

n = 1_000_000
x = np.linspace(0, 10, n)

start = time.perf_counter()
y_loop = [0.0] * n
for i in range(n):
    y_loop[i] = x[i] ** 2 + 3 * x[i] + 1
t_loop = time.perf_counter() - start

start = time.perf_counter()
y_vec = x ** 2 + 3 * x + 1
t_vec = time.perf_counter() - start

print(f"Loop time       : {t_loop:.3f} s")
print(f"Vectorised time : {t_vec:.4f} s")
print("Same answers?   :", np.allclose(y_loop, y_vec))
print(f"NumPy was roughly {t_loop / t_vec:.0f} times faster on this machine")
