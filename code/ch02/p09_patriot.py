# Program 2.9: The Patriot missile clock error (1991)
# The system counted time in tenths of a second and stored 0.1 in a 24-bit
# fixed-point register, chopping the binary expansion.
from fractions import Fraction

bits = 23                                   # bits after the binary point kept
stored = Fraction(int(Fraction(1, 10) * 2**bits), 2**bits)
error_per_tick = Fraction(1, 10) - stored
print("0.1 stored as        :", float(stored))
print("Error per 0.1 s tick :", f"{float(error_per_tick):.3e} s")

hours = 100
ticks = hours * 3600 * 10
clock_error = float(error_per_tick * ticks)
print(f"After {hours} hours      : {ticks} ticks, clock error = {clock_error:.4f} s")

scud_speed = 1676.0                          # m/s, approximate
print(f"A Scud moves about {scud_speed * clock_error:.0f} m in that time")
