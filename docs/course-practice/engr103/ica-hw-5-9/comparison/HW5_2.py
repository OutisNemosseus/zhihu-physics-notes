# Lecture references (original excerpts and page images are on the study page):
# L05, PDF pages 5, 9, 12.
# L03, PDF pages 29, 32, 33.
# Assignment formulas/parameters: HW 5, p. 2; adapted from ICA 5.3.
# """Tong Su | ENGR 103 ICA 5-3 | Projectile height and speed on three worlds."""
"""Tong Su | ENGR 103 HW 5-2 | Cylinder area/volume function and plots."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


# def prohvt(v0, theta, tf, t0=0, g=9.81):
def cylsav(r, h):
    # """Return height (m), speed (m/s), and time (s) from t0 to tf."""
    """Return total cylinder surface area (in^2) and volume (in^3)."""
    # t = np.linspace(t0, tf, 300)
    # theta_rad = np.deg2rad(theta)
    # h = v0 * t * np.sin(theta_rad) - g * t**2 / 2
    # v = np.sqrt((v0 * np.cos(theta_rad))**2 +
    #             (v0 * np.sin(theta_rad) - g * t)**2)
    if np.any(np.asarray(r) < 0) or h < 0:
        raise ValueError("Radius and height must be nonnegative.")
    # return h, v, t
    return 2 * np.pi * r * h + 2 * np.pi * r**2, np.pi * r**2 * h


# v0, angle = 25.0, 45.0
# flight_time = lambda gravity: 2 * v0 * np.sin(np.deg2rad(angle)) / gravity
# fig, (ax_h, ax_v) = plt.subplots(2, 1, figsize=(8, 8))
# for name, g in (("Earth", 9.81), ("Mars", 3.73), ("Moon", 1.62)):
    # h, v, t = prohvt(v0, angle, flight_time(g), g=g)
    # ax_h.plot(t, h, label=name)
    # ax_v.plot(t, v, label=name)
if __name__ == "__main__":
    sa12, vol12 = cylsav(12, 25)
    # print(f"{name}: flight time {t[-1]:.3f} s; maximum height {h.max():.3f} m")
    print(f"Test: area={sa12:.5f} in^2, volume={vol12:.5f} in^3")
# ax_h.set(xlabel="Time [s]", ylabel="Height [m]")
# ax_v.set(xlabel="Time [s]", ylabel="Speed [m/s]")
# for ax in (ax_h, ax_v):
    # ax.legend()
    # ax.grid()
# fig.tight_layout()
# fig.savefig(Path(__file__).with_name("ICA5_3.png"), dpi=160)
# plt.show()
    r = np.linspace(0, 10, 200)
    area, volume = cylsav(r, 15)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7))
    ax1.plot(r, area, color="blue", label="Surface area")
    ax2.plot(r, volume, color="blue", label="Volume")
    for ax, ylabel in ((ax1, "Area [in^2]"), (ax2, "Volume [in^3]")):
        ax.set(xlabel="Radius [in]", ylabel=ylabel)
        ax.grid()
        ax.legend()
    fig.tight_layout()
    fig.savefig(Path(__file__).with_name("HW5_2.png"), dpi=160)
