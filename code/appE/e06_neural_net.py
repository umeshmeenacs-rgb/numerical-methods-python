# Program E.6: A tiny neural network fitted to sin(x), with a finite-difference gradient check
import numpy as np

rng = np.random.default_rng(6)
x = np.linspace(-np.pi, np.pi, 64)[:, None]; y = np.sin(x)
H = 16
W1, b1 = rng.normal(0, 1, (1, H)), np.zeros(H); W2, b2 = rng.normal(0, 0.5, (H, 1)), np.zeros(1)

def forward(W1, b1, W2, b2):
    h = np.tanh(x @ W1 + b1); return h, h @ W2 + b2

def loss_grads(W1, b1, W2, b2):
    h, out = forward(W1, b1, W2, b2); e = out - y; L = np.mean(e**2)
    d_out = 2 * e / len(x)                     # back-propagation = chain rule
    gW2, gb2 = h.T @ d_out, d_out.sum(0)
    dh = (d_out @ W2.T) * (1 - h**2)
    gW1, gb1 = x.T @ dh, dh.sum(0)
    return L, (gW1, gb1, gW2, gb2)

L, g = loss_grads(W1, b1, W2, b2)              # gradient check with central differences (Chapter 9)
eps = 1e-6; W1p, W1m = W1.copy(), W1.copy(); W1p[0, 3] += eps; W1m[0, 3] -= eps
num = (loss_grads(W1p, b1, W2, b2)[0] - loss_grads(W1m, b1, W2, b2)[0]) / (2 * eps)
print(f"gradient check: back-propagation {g[0][0, 3]:.8f}, central difference {num:.8f}")

params = [W1, b1, W2, b2]; m = [np.zeros_like(p) for p in params]
for step in range(1, 5001):                    # gradient descent with momentum
    L, grads = loss_grads(*params)
    for p, gp, mp in zip(params, grads, m):
        mp *= 0.9; mp += gp; p -= 0.02 * mp
    if step in (1, 10, 100, 1000, 5000):
        print(f"step {step:5d}: mean squared error {L:.6f}")
