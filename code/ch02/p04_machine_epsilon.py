# Program 2.4: Machine epsilon, overflow and underflow
import sys
import numpy as np

# Find machine epsilon by halving until 1 + eps is no longer bigger than 1
eps = 1.0
steps = 0
while 1.0 + eps / 2 > 1.0:
    eps = eps / 2
    steps += 1
print("Machine epsilon found by halving :", eps, f"(= 2^-{steps})")
print("NumPy's value np.finfo(float).eps:", np.finfo(float).eps)
print("Single precision (float32) eps   :", np.finfo(np.float32).eps)

print("\nLargest double  :", sys.float_info.max)
print("Smallest normal :", sys.float_info.min)
print("Overflow  : 1e308 * 10 =", 1e308 * 10)
print("Underflow : 1e-320 / 1e10 =", 1e-320 / 1e10)
print("Spacing of doubles near 1   :", np.spacing(1.0))
print("Spacing of doubles near 1e16:", np.spacing(1e16))
print("So 1e16 + 1 == 1e16 ?", 1e16 + 1 == 1e16)
