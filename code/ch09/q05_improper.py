# Program 9.16: Improper integrals - a singular point and an infinite range
import math
import numpy as np
from scipy import integrate

# (a) integral_0^1 cos(x)/sqrt(x) dx: substitute x = t^2, dx = 2t dt -> integral_0^1 2 cos(t^2) dt
t = np.linspace(0, 1, 41)
smooth = integrate.simpson(2 * np.cos(t**2), x=t)
print(f"(a) after substitution, Simpson with 40 strips: {smooth:.10f}")
print(f"    quad on the original integral            : {integrate.quad(lambda x: math.cos(x) / math.sqrt(x), 0, 1)[0]:.10f}")
# (b) integral_0^inf dx/(1 + x^2) = pi/2: substitute x = tan(u) -> integral_0^(pi/2) du
print(f"(b) quad over [0, inf): {integrate.quad(lambda x: 1 / (1 + x * x), 0, np.inf)[0]:.10f}, pi/2 = {math.pi / 2:.10f}")
# (c) truncating the range: integral_0^L e^(-x) dx misses e^(-L)
for L in [5, 10, 20]:
    print(f"    truncate integral of e^-x at L = {L:2d}: missing tail = {math.exp(-L):.1e}")
