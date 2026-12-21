# Program 2.10: Converting between decimal, binary, octal and hexadecimal
def to_base(n, base):
    """Integer n >= 0 to a string in the given base, by repeated division."""
    digits = "0123456789ABCDEF"
    if n == 0:
        return "0"
    out = ""
    while n > 0:
        n, r = divmod(n, base)
        out = digits[r] + out          # remainders are read from bottom to top
    return out

def fraction_to_binary(f, bits=12):
    """Fraction 0 <= f < 1 to binary by repeated doubling."""
    out = "0."
    for _ in range(bits):
        f *= 2
        d = int(f)
        out += str(d)
        f -= d
    return out

for n in [13, 156, 2026]:
    print(f"{n:5d} = binary {to_base(n, 2):>12s} = octal {to_base(n, 8):>5s} = hex {to_base(n, 16):>4s}")
print("Check with Python:", bin(2026), oct(2026), hex(2026))
print("binary 101101 =", int("101101", 2), "  hex 7E7 =", int("7E7", 16))
for f in [0.625, 0.1, 0.3]:
    print(f"{f} = {fraction_to_binary(f)}...")
