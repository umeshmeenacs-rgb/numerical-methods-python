# Program 3.1: Locating roots by tabulating f and looking for sign changes
import numpy as np

def f(x):
    return x**3 - 2*x - 5

def find_brackets(f, a, b, n):
    """Split [a, b] into n parts; return the sub-intervals where f changes sign."""
    xs = np.linspace(a, b, n + 1)
    brackets = []
    for left, right in zip(xs[:-1], xs[1:]):
        if f(left) * f(right) <= 0:
            brackets.append((float(left), float(right)))
    return brackets

print("   x      f(x)")
for x in range(-3, 4):
    print(f"{x:4d}  {f(x):6d}")
print("Sign change brackets:", find_brackets(f, -3, 3, 6))
print("Finer search        :", [(round(a, 2), round(b, 2)) for a, b in find_brackets(f, 2, 3, 10)])
