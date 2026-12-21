# Case study 4: Removing noise from an image with the heat equation
import numpy as np

rng = np.random.default_rng(2)
n = 128
x = np.linspace(-1, 1, n); X, Y = np.meshgrid(x, x)
clean = ((X**2 + Y**2) < 0.4).astype(float) * 0.8 + (np.abs(X - Y) < 0.1) * 0.2
noisy = clean + rng.normal(0, 0.25, clean.shape)

def diffuse(img, steps, r=0.2):
    u = img.copy()
    for _ in range(steps):
        p = np.pad(u, 1, mode="edge")                     # insulated (Neumann) image borders
        u = u + r * (p[2:, 1:-1] + p[:-2, 1:-1] + p[1:-1, 2:] + p[1:-1, :-2] - 4 * u)
    return u

err = lambda a: np.sqrt(np.mean((a - clean)**2))
print(f"noisy image          : RMS error {err(noisy):.4f}")
for s in [5, 20, 80]:
    print(f"after {s:2d} heat steps  : RMS error {err(diffuse(noisy, s)):.4f}")
np.save("cs4_images.npy", np.stack([clean, noisy, diffuse(noisy, 20), diffuse(noisy, 80)]))
import os; os.remove("cs4_images.npy")
