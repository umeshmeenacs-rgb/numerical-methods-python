# Lab 37: Ordinary and weighted least-squares lines
import numpy as np
x = np.array([0., 1, 2, 3, 4]); y = np.array([1.1, 2.9, 5.2, 6.8, 9.5]); s = np.array([0.1, 0.1, 0.2, 0.2, 1.0])
print("ordinary (a, b):", np.round(np.polyfit(x, y, 1)[::-1], 4))
print("weighted (a, b):", np.round(np.polyfit(x, y, 1, w=1 / s)[::-1], 4))
