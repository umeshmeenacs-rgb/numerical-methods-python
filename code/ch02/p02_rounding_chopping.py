# Program 2.2: Rounding and chopping to n significant digits
import math

def chop(x, n):
    """Keep only the first n significant digits of x (cut the rest)."""
    if x == 0:
        return 0.0
    e = math.floor(math.log10(abs(x)))
    factor = 10 ** (n - 1 - e)
    return math.trunc(x * factor) / factor

def round_sig(x, n):
    """Round x to n significant digits."""
    if x == 0:
        return 0.0
    e = math.floor(math.log10(abs(x)))
    return round(x, n - 1 - e)

for x in [2 / 3, math.pi, math.e, 123456.789]:
    print(f"x = {x:.10g}")
    for n in [3, 5]:
        c, r = chop(x, n), round_sig(x, n)
        print(f"   n={n}: chopped = {c:<12.10g} error = {abs(x - c):.2e}"
              f"   rounded = {r:<12.10g} error = {abs(x - r):.2e}")
