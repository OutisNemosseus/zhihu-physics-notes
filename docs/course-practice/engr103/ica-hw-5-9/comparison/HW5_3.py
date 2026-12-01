# Lecture references (original excerpts and page images are on the study page):
# L05, PDF pages 5, 9, 12.
# L03, PDF pages 29, 32, 33.
# Assignment formulas/parameters: HW 5, p. 3; adapted from ICA 5.3.
# """Tong Su | ENGR 103 ICA 5-3 | Projectile height and speed on three worlds."""
"""Tong Su | ENGR 103 HW 5-3 | Upper and lower halves of an ellipse."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


# def prohvt(v0, theta, tf, t0=0, g=9.81):
def ellipse(a, b, h=0, k=0):
    # """Return height (m), speed (m/s), and time (s) from t0 to tf."""
    """Return x, upper y, lower y; a/b are semi-axes, h/k center."""
    # t = np.linspace(t0, tf, 300)
    # theta_rad = np.deg2rad(theta)
    # h = v0 * t * np.sin(theta_rad) - g * t**2 / 2
    # v = np.sqrt((v0 * np.cos(theta_rad))**2 +
    #             (v0 * np.sin(theta_rad) - g * t)**2)
    if a <= 0 or b <= 0:
        raise ValueError("Semi-axes must be positive.")
    x = np.linspace(-a, 2 * a, 301)  # Range stated in HW 5, p. 3.
    radicand = 1 - ((x - h) / a)**2
    y = np.full_like(x, np.nan)  # Outside [h-a,h+a], no real y exists.
    valid = radicand >= 0
    y[valid] = b * np.sqrt(radicand[valid])
    # return h, v, t
    return x, y + k, -y + k


# v0, angle = 25.0, 45.0
# flight_time = lambda gravity: 2 * v0 * np.sin(np.deg2rad(angle)) / gravity
# fig, (ax_h, ax_v) = plt.subplots(2, 1, figsize=(8, 8))
# for name, g in (("Earth", 9.81), ("Mars", 3.73), ("Moon", 1.62)):
    # h, v, t = prohvt(v0, angle, flight_time(g), g=g)
    # ax_h.plot(t, h, label=name)
    # ax_v.plot(t, v, label=name)
    # print(f"{name}: flight time {t[-1]:.3f} s; maximum height {h.max():.3f} m")
# ax_h.set(xlabel="Time [s]", ylabel="Height [m]")
# ax_v.set(xlabel="Time [s]", ylabel="Speed [m/s]")
# for ax in (ax_h, ax_v):
if __name__ == "__main__":
    x, top, bottom = ellipse(6, 3, 3, 1)
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(x, top, label="Upper half")
    ax.plot(x, bottom, label="Lower half")
    ax.set_aspect("equal")
    ax.set(xlabel="x [cm]", ylabel="y [cm]", title="Ellipse centered at (3, 1) cm")
    ax.grid()
    ax.legend()
    # ax.grid()
# fig.tight_layout()
# fig.savefig(Path(__file__).with_name("ICA5_3.png"), dpi=160)
# plt.show()
    fig.tight_layout()
    fig.savefig(Path(__file__).with_name("HW5_3.png"), dpi=160)
