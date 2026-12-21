# Program 9.1: Derivatives from difference formulas, f(x) = e^x at x = 1
import math

f, x, exact = math.exp, 1.0, math.exp(1.0)   # f'(1) = f''(1) = e
print("     h      forward error   backward error   central error   2nd-derivative error")
for h in [0.1, 0.05, 0.025, 0.0125]:
    fwd = (f(x + h) - f(x)) / h
    bwd = (f(x) - f(x - h)) / h
    cen = (f(x + h) - f(x - h)) / (2 * h)
    sec = (f(x + h) - 2 * f(x) + f(x - h)) / h**2
    print(f"{h:8.4f}   {abs(fwd - exact):13.3e}   {abs(bwd - exact):14.3e}"
          f"   {abs(cen - exact):13.3e}   {abs(sec - exact):20.3e}")
print("Halving h: forward/backward errors halve (order 1); central errors quarter (order 2).")
