# Lab 22: fitting y = a e^(bx)
import numpy as np
x = np.array([0., 2., 4., 6.]); y = np.array([5.0, 9.1, 16.6, 30.2])
b, A = np.polyfit(x, np.log(y), 1)
print(f"a = {np.exp(A):.4f}, b = {b:.4f}")
