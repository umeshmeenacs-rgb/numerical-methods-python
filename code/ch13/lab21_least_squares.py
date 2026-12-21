# Lab 21: least-squares line and parabola
import numpy as np
x = np.array([1., 2., 3., 4., 5.]); y = np.array([5., 12., 26., 60., 97.])
print("line     (b, a)   :", np.round(np.polyfit(x, y, 1), 4))
print("parabola (c, b, a):", np.round(np.polyfit(x, y, 2), 4))
