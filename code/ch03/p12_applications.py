# Program 3.12: Two applications of root finding
from scipy import optimize

# (a) Internal rate of return (IRR) of an investment.
# Pay Rs 1,00,000 now and receive Rs 30,000 at the end of each of 5 years.
cash = [-100000, 30000, 30000, 30000, 30000, 30000]
npv = lambda r: sum(c / (1 + r) ** t for t, c in enumerate(cash))
irr = optimize.brentq(npv, 0.0, 1.0)
print(f"(a) IRR = {100 * irr:.3f} % per year   (NPV at IRR = {npv(irr):.2e})")

# (b) How deep does a floating ball sink? A wooden ball of radius R = 0.1 m and
# density 600 kg/m^3 floats in water. The depth h satisfies
#   h^3 - 3 R h^2 + 4 R^3 rho_ball / rho_water = 0,   0 < h < 2R.
R, rho_b, rho_w = 0.1, 600.0, 1000.0
g = lambda h: h**3 - 3*R*h**2 + 4*R**3*rho_b/rho_w
h = optimize.brentq(g, 0.0, 2*R)
print(f"(b) The ball sinks to a depth of {h:.5f} m ({100*h/(2*R):.1f} % of its diameter)")
