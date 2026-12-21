# Program 2.1: Absolute, relative and percentage error
import math

def errors(true, approx):
    abs_err = abs(true - approx)
    rel_err = abs_err / abs(true)
    return abs_err, rel_err, 100 * rel_err

def correct_digits(true, approx):
    """Number of significant digits of approx that are correct:
    largest n with |true - approx| <= 0.5 * 10**(e - n + 1),
    where 10**e is the leading power of ten of true."""
    e = math.floor(math.log10(abs(true)))
    err = abs(true - approx)
    n = 0
    while err <= 0.5 * 10 ** (e - n):
        n += 1
    return n

pi = math.pi
print(f"{'approximation':>14} {'abs error':>12} {'rel error':>12} {'% error':>10} {'sig. digits':>12}")
for name, value in [("3.14", 3.14), ("22/7", 22 / 7), ("3.1416", 3.1416), ("355/113", 355 / 113)]:
    a, r, p = errors(pi, value)
    print(f"{name:>14} {a:12.3e} {r:12.3e} {p:10.5f} {correct_digits(pi, value):12d}")

# The same absolute error can be large or small in relative terms
print()
for true, approx, what in [(1.0, 0.99, "1 m rod measured as 0.99 m"),
                           (10000.0, 9999.99, "10 km road measured 1 cm short")]:
    a, r, p = errors(true, approx)
    print(f"{what:32s} abs = {a:.2f}   rel = {r:.1e}")
