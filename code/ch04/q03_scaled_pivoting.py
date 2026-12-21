# Program 4.13: Scaled partial pivoting, shown in 4-significant-digit arithmetic
#   30.00 x + 591400 y = 591700
#   5.291 x -  6.130 y = 46.78        exact solution x = 10, y = 1
from decimal import Decimal as D, Context

ctx = Context(prec=4)                      # every operation is rounded to 4 digits

def solve2(rows, swap):
    (a, b, c), (d, e, f) = rows
    if swap:
        (a, b, c), (d, e, f) = (d, e, f), (a, b, c)
    m = ctx.divide(d, a)
    e2 = ctx.subtract(e, ctx.multiply(m, b))
    f2 = ctx.subtract(f, ctx.multiply(m, c))
    y = ctx.divide(f2, e2)
    x = ctx.divide(ctx.subtract(c, ctx.multiply(b, y)), a)
    return x, y

rows = [(D("30.00"), D("591400"), D("591700")), (D("5.291"), D("-6.130"), D("46.78"))]
s1, s2 = D("591400"), D("6.130")           # scale factors: largest |entry| in each row
print("Partial pivoting compares |30.00| with |5.291| -> keeps row 1 as pivot row")
x, y = solve2(rows, swap=False)
print(f"   x = {float(x):.4g}, y = {float(y):.4g}")
print(f"Scaled pivoting compares 30.00/591400 = {ctx.divide(D('30.00'), s1)} with "
      f"5.291/6.130 = {ctx.divide(D('5.291'), s2)} -> swaps the rows")
x, y = solve2(rows, swap=True)
print(f"   x = {float(x):.4g}, y = {float(y):.4g}")
