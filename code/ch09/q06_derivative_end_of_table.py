# Program 9.14: Derivative at the end of a table using Newton's backward differences
#   f'(x_n) = (1/h) [ nabla y + nabla^2 y / 2 + nabla^3 y / 3 + nabla^4 y / 4 + ... ]
import numpy as np

x = np.array([1.0, 1.2, 1.4, 1.6, 1.8, 2.0])
y = np.round(np.exp(x), 4)
h = 0.2
d = [y]
while len(d[-1]) > 1:
    d.append(np.diff(d[-1]))
N = [d[k][-1] for k in range(1, 5)]
fp = (N[0] + N[1] / 2 + N[2] / 3 + N[3] / 4) / h
print("last backward differences:", np.round(N, 4))
print(f"f'(2.0) ~ {fp:.4f}, exact e^2 = {np.exp(2):.4f}")
