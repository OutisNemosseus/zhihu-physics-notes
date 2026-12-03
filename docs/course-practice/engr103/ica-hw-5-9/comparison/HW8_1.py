'''
Name: Tong Su
Date: 2026-12-03
ENGR 103 - HW 8-1
Write and read theta, y1, y2 in a text file with five decimal places.
'''
import numpy as np
import matplotlib.pyplot as plt


# Write the rows using a context manager (L08, p. 18).
# def file_write2(filename, t, v1, v2):
def filewrite(filename, theta, y1, y2):
    with open(filename, 'w') as f:
        f.write('theta, y1, y2\n')
        for i in range(len(theta)):
            # f.write(f'{t[i]}, {v1[i]}, {v2[i]}\n')
            f.write(f'{theta[i]:.5f}, {y1[i]:.5f}, {y2[i]:.5f}\n')


# Read text rows into three NumPy arrays (L08, pp. 20-24, and L02, p. 24).
# def file_read(filename):
def fileread(filename):
    with open(filename, 'r') as f:
        header = f.readline().strip()
        lines = f.readlines()

    theta = np.zeros(len(lines))
    y1 = np.zeros(len(lines))
    y2 = np.zeros(len(lines))
    for i, line in enumerate(lines):
        values = line.strip().split(',')
        theta[i] = float(values[0])
        y1[i] = float(values[1])
        y2[i] = float(values[2])
    return theta, y1, y2


# Sample both signals (L02, pp. 29, 58).
# t = np.linspace(0, 0.1, 41)
theta = np.linspace(0, 4 * np.pi, 100)
# v1 = 8 * np.cos(80 * t + np.deg2rad(-35))
y1 = 3 * np.sin(theta)
# v2 = 12 * np.sin(80 * t + np.deg2rad(65))
y2 = 7 * np.cos(theta)

# Write the data, read it back and check the returned values.
filewrite('sinusoidal_1.txt', theta, y1, y2)
theta_r, y1_r, y2_r = fileread('sinusoidal_1.txt')
assert np.allclose(y1, y1_r, atol=0.000005, rtol=0)


# Plot the original signals alongside the saved data (L03, pp. 29, 32-33).
fig = plt.figure(constrained_layout=True)
# ax1 = plt.subplot(2, 2, (1, 3))
ax1 = plt.subplot(1, 2, 1)
ax2 = plt.subplot(1, 2, 2)

ax1.plot(theta, y1, "b-", lw=2, label=r"$y_1(\theta) = 3 \sin(\theta)$")
ax1.plot(theta, y2, "r--", lw=2, label=r"$y_2(\theta) = 7 \cos(\theta)$")
ax1.set_title("Sinusoidal Functions (Write to txt)", color="blue", fontweight="bold", fontsize=11)
ax1.set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
ax1.set_ylabel("Distance (y) [cm]", color="blue")
ax1.grid(c="blue", ls=":", lw=0.5)
ax1.legend(loc="lower left", fontsize=8)

ax2.plot(theta_r, y1_r, "b-", lw=2, label=r"$y_1(\theta)$")
ax2.plot(theta_r, y2_r, "r--", lw=2, label=r"$y_2(\theta)$")
ax2.set_title("Sinusoidal Functions (Read from txt)", color="blue", fontweight="bold", fontsize=11)
ax2.set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
ax2.set_ylabel("Distance (y) [cm]", color="blue")
ax2.grid(c="blue", ls=":", lw=0.5)
ax2.legend(loc="lower left", fontsize=8)

fig.savefig('HW8_1.png', dpi=160)
plt.show()
