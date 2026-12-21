# Program 2.11: Simulating 4-digit normalised decimal floating-point arithmetic
# Numbers are stored as 0.d1d2d3d4 x 10^e with d1 != 0 (rounded to 4 digits).
from decimal import Decimal, Context, ROUND_HALF_EVEN

ctx = Context(prec=4, rounding=ROUND_HALF_EVEN)
fl = lambda x: ctx.create_decimal(x)          # store a number with 4 significant digits

def show(label, value):
    sign, digits, exp = value.as_tuple()
    mant = "".join(map(str, digits)).ljust(4, "0")
    e = len(digits) + exp
    print(f"{label:28s} = {value}   (normalised: {'-' if sign else ''}0.{mant} x 10^{e})")

a, b, c = fl("0.5665E1"), fl("0.5556E-1"), fl("0.2345E1")
show("a", a); show("b", b)
show("a + b", ctx.add(a, b))
show("a - b", ctx.subtract(a, b))
show("a * b", ctx.multiply(a, b))
show("a / b", ctx.divide(a, b))

# Associativity fails: (x + y) + z need not equal x + (y + z)
x, y, z = fl("1000"), fl("0.4"), fl("0.4")
left = ctx.add(ctx.add(x, y), z)
right = ctx.add(x, ctx.add(y, z))
print(f"\n(1000 + 0.4) + 0.4 = {left}   but   1000 + (0.4 + 0.4) = {right}")
