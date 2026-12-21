# Lab 18: Lagrange interpolation for unequal spacing
x = [5., 6., 9., 11.]; y = [12., 13., 14., 16.]
def L(xp):
    s = 0.0
    for i in range(4):
        t = y[i]
        for j in range(4):
            if j != i: t *= (xp - x[j]) / (x[i] - x[j])
        s += t
    return s
print(f"f(10) = {L(10):.4f}")
