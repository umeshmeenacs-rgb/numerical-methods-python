# Program 2.3: How a computer really stores 0.1
import struct
from decimal import Decimal

print("0.1 + 0.2        =", 0.1 + 0.2)
print("0.1 + 0.2 == 0.3 ?", 0.1 + 0.2 == 0.3)
print("Exact value stored for 0.1:")
print("  ", Decimal(0.1))

def ieee_parts(x):
    """Split a 64-bit float into sign, exponent and fraction bits."""
    bits = struct.unpack(">Q", struct.pack(">d", x))[0]
    b = f"{bits:064b}"
    sign, exponent, fraction = b[0], b[1:12], b[12:]
    return sign, exponent, fraction

for x in [1.0, -2.5, 0.1]:
    s, e, f = ieee_parts(x)
    print(f"\nx = {x}")
    print(f"  sign bit      : {s}")
    print(f"  exponent bits : {e}  (stored {int(e, 2)}, actual {int(e, 2) - 1023})")
    print(f"  fraction bits : {f[:26]}...")
