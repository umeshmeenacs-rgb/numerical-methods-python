# Program 9.15: Adaptive Simpson integration - small steps only where needed
import math

calls = 0
def f(x):
    global calls
    calls += 1
    return math.sqrt(x)              # infinite slope at x = 0 makes uniform rules slow

intervals = []
def simpson(a, b, fa, fm, fb):
    return (b - a) / 6 * (fa + 4 * fm + fb)

def adaptive(a, b, fa, fm, fb, whole, tol):
    m = (a + b) / 2
    lm, rm = f((a + m) / 2), f((m + b) / 2)
    left, right = simpson(a, m, fa, lm, fm), simpson(m, b, fm, rm, fb)
    if abs(left + right - whole) < 15 * tol:            # error estimate of Simpson's rule
        intervals.append((a, b))
        return left + right + (left + right - whole) / 15
    return adaptive(a, m, fa, lm, fm, left, tol / 2) + adaptive(m, b, fm, rm, fb, right, tol / 2)

fa, fm, fb = f(0.0), f(0.5), f(1.0)
I = adaptive(0.0, 1.0, fa, fm, fb, simpson(0, 1, fa, fm, fb), 1e-8)
print(f"integral of sqrt(x) on [0,1] = {I:.10f} (exact 2/3), error {abs(I - 2/3):.1e}")
print(f"function evaluations: {calls}, accepted intervals: {len(intervals)}")
print("smallest interval width:", min(b - a for a, b in intervals), " largest:", max(b - a for a, b in intervals))
