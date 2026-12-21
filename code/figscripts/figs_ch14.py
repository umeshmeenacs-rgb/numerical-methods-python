import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

g, c, v0 = 9.81, 0.01, 30.0
def traj(a, cc):
    th = np.radians(a); ground = lambda t, u: u[1]; ground.terminal, ground.direction = True, -1
    s = solve_ivp(lambda t, u: [u[2], u[3], -cc*np.hypot(u[2], u[3])*u[2], -g - cc*np.hypot(u[2], u[3])*u[3]], [0, 20], [0, 0, v0*np.cos(th), v0*np.sin(th)], events=ground, max_step=0.01)
    return s.y[0], s.y[1]
F, ax = fig(5.6, 3.0)
for a, col in [(26.537, BLUE), (56.479, GREEN)]:
    x, y = traj(a, c); ax.plot(x, y, color=col, label=f"{a:.1f}$^\\circ$ with air resistance")
    x, y = traj(a, 0); ax.plot(x, y, ":", color=col, lw=1, label=f"{a:.1f}$^\\circ$ without air")
ax.plot(50, 0, "v", color=RED, ms=10); ax.text(51, 1, "target", color=RED, fontsize=8)
ax.set_xlabel("distance (m)"); ax.set_ylabel("height (m)"); ax.legend(fontsize=7); ax.set_ylim(0, None)
save(F, "ch14_projectile")

def accel(p): return -p/np.linalg.norm(p)**3
def run(method, h=0.05, orbits=10):
    p, v = np.array([1.0, 0]), np.array([0, 1.0]); P = [p]; E = []
    for _ in range(int(round(orbits*2*np.pi/h))):
        if method == "Euler": p, v = p + h*v, v + h*accel(p)
        elif method == "RK4":
            Fn = lambda s: np.r_[s[2:], accel(s[:2])]; s = np.r_[p, v]
            k1 = Fn(s); k2 = Fn(s + h/2*k1); k3 = Fn(s + h/2*k2); k4 = Fn(s + h*k3); s = s + h/6*(k1 + 2*k2 + 2*k3 + k4); p, v = s[:2], s[2:]
        else: vh = v + h/2*accel(p); p = p + h*vh; v = vh + h/2*accel(p)
        P.append(p); E.append(0.5*v@v - 1/np.linalg.norm(p))
    return np.array(P), np.array(E)
F, axs = plt.subplots(1, 2, figsize=(6.6, 3.0))
for m, col in [("Euler", RED), ("RK4", BLUE), ("Verlet", GREEN)]:
    P, E = run(m); axs[0].plot(P[:, 0], P[:, 1], color=col, lw=0.8, label=m)
    axs[1].semilogy(np.arange(1, len(E)+1)*0.05/(2*np.pi), np.abs(E + 0.5) + 1e-16, color=col, lw=1, label=m)
axs[0].plot(0, 0, "o", color="orange", ms=8); axs[0].set_aspect("equal"); axs[0].legend(fontsize=7); axs[0].set_title("orbits over 10 revolutions", fontsize=9)
axs[1].set_xlabel("revolutions"); axs[1].set_ylabel("energy error"); axs[1].legend(fontsize=7)
F.tight_layout(); save(F, "ch14_orbit")

rng = np.random.default_rng(2); n = 128; x = np.linspace(-1, 1, n); X, Y = np.meshgrid(x, x)
clean = ((X**2 + Y**2) < 0.4).astype(float)*0.8 + (np.abs(X - Y) < 0.1)*0.2; noisy = clean + rng.normal(0, 0.25, clean.shape)
def diffuse(img, steps, r=0.2):
    u = img.copy()
    for _ in range(steps):
        p = np.pad(u, 1, mode="edge"); u = u + r*(p[2:, 1:-1] + p[:-2, 1:-1] + p[1:-1, 2:] + p[1:-1, :-2] - 4*u)
    return u
F, axs = plt.subplots(1, 4, figsize=(6.8, 1.9))
for ax, (im, t) in zip(axs, [(clean, "clean"), (noisy, "noisy"), (diffuse(noisy, 5), "5 heat steps"), (diffuse(noisy, 80), "80 heat steps")]):
    ax.imshow(im, cmap="gray", vmin=-0.2, vmax=1.2); ax.set_title(t, fontsize=8); ax.set_xticks([]); ax.set_yticks([])
F.tight_layout(); save(F, "ch14_image")

ka, ke, V, dose = 1.2, 0.17, 40.0, 500.0; tau = 8; u = np.array([dose, 0.0]); T, C = [], []
for k in range(9):
    s = solve_ivp(lambda t, y: [-ka*y[0], ka*y[0]/V - ke*y[1]], [0, tau], u, t_eval=np.linspace(0, tau, 200)); T.append(s.t + k*tau); C.append(s.y[1]); u = s.y[:, -1] + [dose, 0]
T = np.concatenate(T); C = np.concatenate(C)
F, ax = fig(5.6, 2.8)
ax.axhspan(4, 15, color=GREEN, alpha=0.1); ax.text(1, 14, "therapeutic window (illustrative)", fontsize=8, color=GREEN)
ax.plot(T, C, color=BLUE); ax.vlines(np.arange(0, 72, tau), 0, 1, color=RED); ax.text(0.5, 1.3, "doses", color=RED, fontsize=8)
ax.set_xlabel("time (h)"); ax.set_ylabel("concentration (mg/L)"); ax.set_ylim(0, 16)
save(F, "ch14_pk")
