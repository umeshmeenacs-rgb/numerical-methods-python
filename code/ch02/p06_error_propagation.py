# Program 2.6: Propagation of measurement errors
# A rectangular plot is measured as 120.0 m by 45.0 m, each with error up to 0.1 m.
import itertools

L, W, dL, dW = 120.0, 45.0, 0.1, 0.1
area = L * W
# First-order error formula: dA = |W| dL + |L| dW
dA = W * dL + L * dW
print(f"Area          = {area:.1f} m^2")
print(f"Error bound   = {dA:.2f} m^2  (relative {dA / area:.2e})")
print(f"Sum of relative errors dL/L + dW/W = {dL / L + dW / W:.2e}")

# Check by trying the extreme corners of the measurement box
corners = [(L + s * dL) * (W + t * dW) for s, t in itertools.product([-1, 1], repeat=2)]
print(f"Smallest/largest possible area: {min(corners):.2f}, {max(corners):.2f}")
print(f"Largest actual deviation      : {max(abs(c - area) for c in corners):.2f} m^2")

# Perimeter: errors add for a sum
P, dP = 2 * (L + W), 2 * (dL + dW)
print(f"\nPerimeter = {P:.1f} m with error bound {dP:.1f} m")
