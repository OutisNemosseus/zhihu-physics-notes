"""Tong Su | ENGR 103 HW 5-2 | Cylinder area/volume function and plots."""
# L05, PDF pages 5, 9, 12.
# L03, PDF pages 29, 32, 33.
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


# def prohvt(v0, theta, tf, t0=0, g=9.81):
def cylsav(r, h):
    """Return total cylinder surface area (in^2) and volume (in^3)."""
    if np.any(np.asarray(r) < 0) or h < 0:
        raise ValueError("Radius and height must be nonnegative.")
    # return h, v, t
    return 2 * np.pi * r * h + 2 * np.pi * r**2, np.pi * r**2 * h


sa12, vol12 = cylsav(12, 25)
print(f"Test: area={sa12:.5f} in^2, volume={vol12:.5f} in^3")
r = np.linspace(0, 10, 300)
area, volume = cylsav(r, 15)
fig, (ax_sa, ax_v) = plt.subplots(2, 1, figsize=(8, 8))
ax_sa.plot(r, area, label="Surface area")
ax_v.plot(r, volume, label="Volume")
ax_sa.set(xlabel="Radius [in]", ylabel="Area [in^2]")
ax_v.set(xlabel="Radius [in]", ylabel="Volume [in^3]")
for ax in (ax_sa, ax_v):
    ax.legend()
    ax.grid()
fig.tight_layout()
fig.savefig(Path(__file__).with_name("HW5_2.png"), dpi=160)
plt.show()
