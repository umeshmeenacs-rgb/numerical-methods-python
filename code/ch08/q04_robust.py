# Program 8.12: One bad point - ordinary versus robust fitting
import numpy as np
from scipy.optimize import least_squares

x = np.arange(1., 11.)
y = 2.0 + 0.5 * x + np.array([0.1, -0.2, 0.15, -0.1, 0.05, -0.15, 0.2, -0.05, 0.1, -0.1])
y[7] = 12.0                                      # a recording mistake (should be about 6)
c_ls = np.polyfit(x, y, 1)[::-1]
res = lambda c: c[0] + c[1] * x - y
c_rb = least_squares(res, x0=c_ls, loss="soft_l1", f_scale=0.3).x
print(f"ordinary least squares: y = {c_ls[0]:.4f} + {c_ls[1]:.4f} x")
print(f"robust (soft L1 loss) : y = {c_rb[0]:.4f} + {c_rb[1]:.4f} x")
print("true line used to make the data: y = 2 + 0.5 x")
