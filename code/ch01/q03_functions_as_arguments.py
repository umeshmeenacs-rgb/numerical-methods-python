# Program 1.10: Passing a function to another function - the key idea of numerical code
import math

def tabulate(f, a, b, n):
    """Print f at n+1 equally spaced points of [a, b]. f can be ANY function."""
    h = (b - a) / n
    for k in range(n + 1):
        x = a + k * h
        print(f"  {x:6.3f}   {f(x):10.6f}")

def g(x):
    return x**3 - 2*x - 5

print("Table of g(x) = x^3 - 2x - 5:")
tabulate(g, 2.0, 2.2, 4)
print("Table of math.cos:")
tabulate(math.cos, 0.0, 1.0, 4)
print("Table of a lambda, x -> exp(-x^2):")
tabulate(lambda x: math.exp(-x * x), 0.0, 1.0, 2)
