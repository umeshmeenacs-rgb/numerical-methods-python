# Program 3.4: Fixed-point iteration x = g(x) for x^3 - 2x - 5 = 0
def fixed_point(g, x0, tol=1e-6, max_iter=50):
    x = x0
    print(f"{'k':>3} {'x_k':>16}")
    print(f"{0:3d} {x:16.10f}")
    for k in range(1, max_iter + 1):
        x_new = g(x)
        print(f"{k:3d} {x_new:16.10f}")
        if abs(x_new) > 1e6:
            print("    ... the iterates are blowing up: divergence")
            return None, k
        if abs(x_new - x) < tol:
            return x_new, k
        x = x_new
    return x, max_iter

print("Form 1: x = (2x + 5)^(1/3)    |g'(x)| about 0.15 near the root")
r, k = fixed_point(lambda x: (2*x + 5) ** (1/3), 2.0)
print(f"Converged to {r:.8f} in {k} iterations\n")

print("Form 2: x = (x^3 - 5)/2       |g'(x)| about 6.6 near the root")
fixed_point(lambda x: (x**3 - 5) / 2, 2.0, max_iter=6)
