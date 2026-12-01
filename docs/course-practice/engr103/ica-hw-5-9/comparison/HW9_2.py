# Lecture references (original excerpts and page images are on the study page):
# L09, PDF pages 15, 17.
# L03, PDF pages 29, 32, 33.
# Assignment formulas/parameters: HW 9, p. 2; adapted from ICA 9.2.
# '''
# For: Tong Su
# Date: 2026-11-30
# ENGR 103 - ICA 9-2 | Prepared with ChatGPT for review.
# Source: L09 Engineering Applications, pp. 14-17.
# '''
"""Tong Su | ENGR 103 HW 9-2 | Forward difference versus exact derivative."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# import matplotlib.pyplot as plt
# # L09, p. 17, lines 8-18: sampled function, differences, true derivative.
# N = 10
# ts = np.linspace(0, 5, N, endpoint=True)
# xs = 2*(1-np.exp(-ts))
# dx = np.diff(xs)
# dt = np.diff(ts)
# deriv = 2*np.exp(-ts)
# # L09, p. 17, line 21; p. 14 defines the forward difference at t_i.
# dxdt = dx/dt
# # Correction to p. 17, line 22: use the original left-endpoint times.
# tdxdt = ts[:-1]
# # Plotting added to reproduce the two-panel figure on L09, p. 17.
t = np.linspace(0, 1, 20)  # seconds
y = np.sin(2 * np.pi * t)  # charge, coulombs
derivative_exact = 2 * np.pi * np.cos(2 * np.pi * t)  # amperes
derivative_forward = np.diff(y) / np.diff(t)
# fig, axs = plt.subplots(2, 1, layout='constrained')
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7), sharex=True)
# axs[0].plot(ts, xs, 'b-', lw=2, label=r'$x(t)=2(1-e^{-t})$')
# axs[0].set_title('Position Function')
# axs[0].set_xlabel('Time (t) [sec]')
# axs[0].set_ylabel('Position x(t) [m]')
# axs[0].grid()
# axs[0].legend()
# axs[1].plot(ts, deriv, 'b-', lw=2, label=r'$v(t)=2e^{-t}$')
# axs[1].plot(tdxdt, dxdt, 'r--', lw=2, label='Approximate v(t)')
# axs[1].set_title('Forward Difference Approximation')
# axs[1].set_xlabel('Time (t) [sec]')
# axs[1].set_ylabel('Velocity v(t) [m/sec]')
# axs[1].grid()
# axs[1].legend()
ax1.plot(t, y, "o-", label="Charge")
ax2.plot(t, derivative_exact, "k-", label="Exact current")
ax2.plot(t[:-1], derivative_forward, "ro--", label="Forward difference")
ax1.set(ylabel="Charge [C]", title="Charge and current")
ax2.set(xlabel="Time [s]", ylabel="Current [A]")
for ax in (ax1, ax2):
    ax.grid()
    ax.legend()
fig.tight_layout()
# fig.savefig('ICA9_2.png', dpi=160)
fig.savefig(Path(__file__).with_name("HW9_2.png"), dpi=160)
# plt.show()
