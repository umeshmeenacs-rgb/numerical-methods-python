# Lab 32: Aitken's delta-squared acceleration of x = exp(-x)
import math
x = [0.5]
for _ in range(8): x.append(math.exp(-x[-1]))
for k in range(6):
    a = x[k] - (x[k+1] - x[k])**2 / (x[k+2] - 2*x[k+1] + x[k])
    print(f"k={k}: x_k = {x[k]:.8f}, Aitken = {a:.8f}")
print("root = 0.56714329")
