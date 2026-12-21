# Program 2.7: Truncation error of the Taylor series for e^x at x = 1
import math

x = 1.0
true = math.exp(x)
partial = 0.0
print(" n   sum of terms 0..n    actual error    bound e*x^(n+1)/(n+1)!")
for n in range(0, 13):
    partial += x**n / math.factorial(n)
    err = abs(true - partial)
    bound = math.e * x ** (n + 1) / math.factorial(n + 1)
    print(f"{n:2d}   {partial:.12f}   {err:13.3e}   {bound:13.3e}")
