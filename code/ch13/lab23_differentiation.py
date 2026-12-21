# Lab 23: derivatives from a table (Newton forward)
import numpy as np
y = np.array([7.989, 8.403, 8.781, 9.129, 9.451]); h = 0.1
d = [y]
while len(d[-1]) > 1: d.append(np.diff(d[-1]))
D = [d[k][0] for k in range(5)]
print(f"dy/dx = {(D[1] - D[2]/2 + D[3]/3 - D[4]/4) / h:.4f}, d2y/dx2 = {(D[2] - D[3] + 11*D[4]/12) / h**2:.4f}")
