# Program 3.9: Newton's method at a double root, and the modified method
# f(x) = (x - 1)^2 (x + 2) has a double root at x = 1.
f = lambda x: (x - 1)**2 * (x + 2)
df = lambda x: 2*(x - 1)*(x + 2) + (x - 1)**2

def run(m, x0=2.0, n=8):
    x = x0
    rows = []
    for k in range(1, n + 1):
        if df(x) == 0:
            break
        x = x - m * f(x) / df(x)
        rows.append((k, x, abs(x - 1)))
        if abs(x - 1) < 1e-14:
            break
    return rows

print("Ordinary Newton (m = 1): error is only halved each step")
for k, x, e in run(1):
    print(f"  {k:2d}  x = {x:.12f}   error = {e:.2e}")
print("Modified Newton (m = 2): fast again")
for k, x, e in run(2):
    print(f"  {k:2d}  x = {x:.12f}   error = {e:.2e}")
