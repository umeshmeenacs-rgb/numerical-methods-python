# Program 2.8: A stable and an unstable way to compute the same numbers
# I_n = integral from 0 to 1 of x^n e^(x-1) dx satisfies I_n = 1 - n I_(n-1),
# with I_0 = 1 - 1/e. All I_n are between 0 and 1 and decrease with n.
import math

N = 20
# Forward recurrence (unstable): error is multiplied by n at every step
forward = [1 - 1 / math.e]
for n in range(1, N + 1):
    forward.append(1 - n * forward[-1])

# Backward recurrence (stable): I_(n-1) = (1 - I_n)/n, starting from a rough guess
backward = [0.0] * (N + 1)
guess, start = 0.0, 40
for n in range(start, N, -1):
    guess = (1 - guess) / n
backward[N] = guess
for n in range(N, 0, -1):
    backward[n - 1] = (1 - backward[n]) / n

print(" n     forward recurrence     backward recurrence")
for n in [0, 5, 10, 15, 16, 17, 18, 19, 20]:
    print(f"{n:2d}   {forward[n]:20.10f}   {backward[n]:20.10f}")
