"""Tong Su | ENGR 103 HW 6-1 | Animate y=5 ln(x)+10 and save GIF."""
# L05, PDF pages 30, 31, 32, 33, 34.
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import numpy as np

# t = np.linspace(0, tf, 100)
x = np.linspace(0.1, 20, 100)
# v0, angle, g = 25.0, np.deg2rad(45), 9.81
a, b = 5.0, 10.0
# y = v0 * np.sin(angle) * t - 0.5 * g * t**2
y = a * np.log(x) + b
fig, ax = plt.subplots(figsize=(8, 4))
ax.set(xlim=(0, 20), ylim=(min(0, y.min() - 1), y.max() + 2),
       xlabel="Horizontal distance x [m]", ylabel="Vertical distance y [m]",
       title=r"$y=5\ln(x)+10$")
ax.grid()
line, = ax.plot([], [], "r--", linewidth=2)
point, = ax.plot([], [], "bo")
label = ax.text(0.04, 0.9, "", transform=ax.transAxes)


def update(frame):
    line.set_data(x[:frame + 1], y[:frame + 1])
    point.set_data([x[frame]], [y[frame]])
    label.set_text(f"x = {x[frame]:.2f} m; y = {y[frame]:.2f} m")
    # return line, point
    return line, point, label


# animation = FuncAnimation(fig, update, frames=len(t), interval=40, blit=True)
animation = FuncAnimation(fig, update, frames=len(x), interval=40, blit=True)
animation.save(Path(__file__).with_name("HW6_1.gif"), writer=PillowWriter(fps=20))
update(len(x)-1)
fig.savefig(Path(__file__).with_name("HW6_1.png"), dpi=160)
print("Saved HW6_1.gif")
plt.show()
