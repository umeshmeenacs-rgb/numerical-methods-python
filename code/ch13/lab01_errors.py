# Lab 1: absolute, relative and percentage errors; machine epsilon
import math, numpy as np
true, approx = math.sqrt(2), 1.414
a = abs(true - approx); r = a / true
print(f"abs = {a:.3e}, rel = {r:.3e}, percent = {100*r:.4f}%")
eps = 1.0
while 1.0 + eps / 2 > 1.0: eps /= 2
print("machine epsilon =", eps, "| numpy:", np.finfo(float).eps)
