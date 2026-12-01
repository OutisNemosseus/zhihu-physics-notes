# Lecture references (original excerpts and page images are on the study page):
# L05, PDF pages 30, 31, 32, 33, 34.
# Assignment formulas/parameters: HW 6, p. 1; adapted from ICA 6.1.
# """Tong Su | ENGR 103 ICA 6-1 | Animate a projectile and save a GIF."""
"""Tong Su | ENGR 103 HW 6-1 | Animate y=5 ln(x)+10 and save GIF."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import numpy as np

# v0, angle, g = 25.0, np.deg2rad(45), 9.81
# tf = 2 * v0 * np.sin(angle) / g
# t = np.linspace(0, tf, 100)
# x = v0 * np.cos(angle) * t
x = np.linspace(0.1, 20, 100)
# y = v0 * np.sin(angle) * t - 0.5 * g * t**2
y = 5 * np.log(x) + 10
fig, ax = plt.subplots(figsize=(8, 4))
# ax.set(xlim=(0, x.max() * 1.05), ylim=(0, y.max() * 1.15),
#        xlabel="Horizontal position [m]", ylabel="Height [m]", title="Projectile motion")
ax.set(xlim=(0, 20), ylim=(min(0, y.min() - 1), y.max() + 2),
       xlabel="Horizontal distance x [m]", ylabel="Vertical distance y [m]",
       title=r"$y=5\ln(x)+10$")
ax.grid()
# line, = ax.plot([], [], color="navy")
line, = ax.plot([], [], color="teal", linewidth=2)
point, = ax.plot([], [], "ro")
label = ax.text(0.04, 0.9, "", transform=ax.transAxes)


def update(frame):
    line.set_data(x[:frame + 1], y[:frame + 1])
    point.set_data([x[frame]], [y[frame]])
    label.set_text(f"x = {x[frame]:.2f} m; y = {y[frame]:.2f} m")
    # return line, point
    return line, point, label


# animation = FuncAnimation(fig, update, frames=len(t), interval=40, blit=True)
animation = FuncAnimation(fig, update, frames=len(x), interval=40, blit=True)
# animation.save(Path(__file__).with_name("ICA6_1.gif"), writer=PillowWriter(fps=20))
animation.save(Path(__file__).with_name("HW6_1.gif"), writer=PillowWriter(fps=20))
update(len(x)-1)
fig.savefig(Path(__file__).with_name("HW6_1.png"), dpi=160)
plt.close(fig)
# print(f"Flight time: {tf:.3f} s; GIF saved as ICA6_1.gif")
print("Saved HW6_1.gif")
# plt.show()
