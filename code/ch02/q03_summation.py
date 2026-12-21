# Program 2.14: The order of summation matters - and Kahan's compensated sum
# We add 1/k^2 for k = 1..10^6 in SINGLE precision (float32) to make the effect visible.
import math
import numpy as np

def kahan_sum(values):
    s, c = np.float32(0.0), np.float32(0.0)
    for v in values:
        y = v - c              # subtract the error carried from last time
        t = s + y
        c = (t - s) - y        # what was lost when adding y to s
        s = t
    return s

n = 1_000_000
k = np.arange(1, n + 1, dtype=np.float64)
terms = (1.0 / k**2).astype(np.float32)
true = math.fsum((1.0 / k**2).tolist())        # correctly rounded double-precision sum

def plain(values):
    s = np.float32(0.0)
    for v in values:
        s += v
    return s

for name, s in [("forward  (large to small)", plain(terms)),
                ("backward (small to large)", plain(terms[::-1])),
                ("Kahan, forward order     ", kahan_sum(terms))]:
    print(f"{name}: {float(s):.9f}   error = {abs(float(s) - true):.2e}")
print(f"true partial sum         : {true:.9f}")

s = np.float32(0.0)
for _ in range(1_000_000):
    s += np.float32(0.1)
print(f"\nAdding 0.1 one million times in float32: {float(s):.4f} (should be 100000)")
