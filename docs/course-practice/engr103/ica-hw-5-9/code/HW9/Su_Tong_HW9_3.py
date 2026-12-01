# Lecture references (original excerpts and page images are on the study page):
# L09, PDF pages 25, 26, 27, 28.
# L03, PDF pages 29, 32, 33.
# Assignment formulas/parameters: HW 9, p. 3; adapted from ICA 9.3.
"""Tong Su | ENGR 103 HW 9-3 | Trapezoidal integration of current."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate


def current(t):
    return 2 * np.pi * np.cos(2 * np.pi * t)


a, b = -0.25, 0.25  # s; exact integral is sin(2*pi*b)-sin(2*pi*a)=2 C.
exact = np.sin(2 * np.pi * b) - np.sin(2 * np.pi * a)
fig, axs = plt.subplots(2, 2, figsize=(11, 8))
fine = np.linspace(a, b, 500)
for ax, n in zip(axs.flat, (4, 8, 16, 32)):
    ax.plot(fine, current(fine), "b-", linewidth=2, label="Exact current")
    t = np.linspace(a, b, n + 1)
    y = current(t)
    estimate = integrate.trapezoid(y, t)
    print(f"N={n}: {estimate:.6f} C (exact {exact:.6f} C)")
    ax.plot(t, y, "ro--", markersize=3, label=f"N={n}: {estimate:.4f} C")
    ax.vlines(t, 0, y, color="gray", linewidth=.7)
    ax.fill_between(t, y, alpha=.18)
    ax.set(title=f"N={n}; error={(estimate-exact)/exact*100:.2f}%", xlabel="Time [s]", ylabel="Current [A]")
    ax.grid()
    ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(Path(__file__).with_name("HW9_3.png"), dpi=160)
