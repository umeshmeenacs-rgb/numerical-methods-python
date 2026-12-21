# Lab 24: trapezoidal, Simpson 1/3 and 3/8 rules for integral of 1/(1+x^2) on [0, 6], h = 1
import numpy as np
x = np.arange(7.); y = 1 / (1 + x**2)
T = 0.5 * (y[0] + y[-1] + 2 * y[1:-1].sum())
S = (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum()) / 3
E = 3 / 8 * (y[0] + 3*y[1] + 3*y[2] + 2*y[3] + 3*y[4] + 3*y[5] + y[6])
print(f"trapezoidal = {T:.6f}, Simpson 1/3 = {S:.6f}, Simpson 3/8 = {E:.6f}, exact = {np.arctan(6):.6f}")
