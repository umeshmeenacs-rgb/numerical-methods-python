# Program 9.3: Derivatives from a table using Newton's forward differences
# f'(x0)  = (1/h)   [D y0 - D^2 y0/2 + D^3 y0/3 - D^4 y0/4 + ...]
# f''(x0) = (1/h^2) [D^2 y0 - D^3 y0 + (11/12) D^4 y0 - ...]
import numpy as np

x = np.array([1.0, 1.2, 1.4, 1.6, 1.8, 2.0])
y = np.round(np.exp(x), 4)                     # a 4-decimal table of e^x
h = x[1] - x[0]
d = [y]
while len(d[-1]) > 1:
    d.append(np.diff(d[-1]))
D1, D2, D3, D4 = d[1][0], d[2][0], d[3][0], d[4][0]
print("Table y:", y)
print("Leading differences:", round(D1, 4), round(D2, 4), round(D3, 4), round(D4, 4))
fp = (D1 - D2 / 2 + D3 / 3 - D4 / 4) / h
fpp = (D2 - D3 + 11 * D4 / 12) / h**2
print(f"f'(1.0)  ~ {fp:.4f}   (exact e = {np.e:.4f})")
print(f"f''(1.0) ~ {fpp:.4f}   (exact e = {np.e:.4f})")
