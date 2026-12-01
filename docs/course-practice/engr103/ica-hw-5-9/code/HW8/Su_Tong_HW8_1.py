# Lecture references (original excerpts and page images are on the study page):
# L08, PDF pages 18.
# L08, PDF pages 21, 22, 23.
# L02, PDF pages 29, 58.
# L03, PDF pages 29, 32, 33.
# Assignment formulas/parameters: HW 8, p. 1; adapted from ICA 8.1.
'''
Name: Tong Su
Date: 2026-11-25
ENGR 103 - HW 8-1
Use filewrite to save 100 samples of theta, y1 = 3 sin(theta) and y2 = 7 cos(theta)
from 0 to 4*pi in sinusoidal_1.txt, with column labels, a comma and a space between
values, and five decimal places. Use with open in both filewrite and fileread,
then plot the original curves on the left and the values read from the text file on the right.
'''
import numpy as np
import matplotlib.pyplot as plt


# Write each row with a comma and a space, using five decimal places for HW 8-1 (L08, pp. 12-13, 18 and ICA 8-1).
def filewrite(filename, theta, y1, y2):
    with open(filename, 'w') as f:
        f.write('theta, y1, y2\n')
        for i in range(len(theta)):
            f.write(f'{theta[i]:.5f}, {y1[i]:.5f}, {y2[i]:.5f}\n')


# Skip the text header, split each row and convert its three fields to floats (L08, pp. 20-23 and ICA 8-1).
def fileread(filename):
    with open(filename, 'r') as f:
        header = f.readline().strip()
        lines = f.readlines()
    theta_r = np.zeros(len(lines))
    y1_r = np.zeros(len(lines))
    y2_r = np.zeros(len(lines))
    for i, line in enumerate(lines):
        line_strings = line.strip().split(', ')
        theta_r[i] = float(line_strings[0])
        y1_r[i] = float(line_strings[1])
        y2_r[i] = float(line_strings[2])
    return theta_r, y1_r, y2_r


# ICA 8-1 uses linspace, sin and cos (L02, pp. 29, 58); HW 8-1, p. 1 gives the range, 100 samples and both formulas.
theta = np.linspace(0, 4 * np.pi, 100)
y1 = 3 * np.sin(theta)
y2 = 7 * np.cos(theta)

# ICA 8-1: write the data, then unpack the three returned arrays. HW 8-1, p. 1 specifies the text filename.
filewrite('sinusoidal_1.txt', theta, y1, y2)
theta_r, y1_r, y2_r = fileread('sinusoidal_1.txt')

# One row of two axes: L03, p. 28 (plt.subplots) and ICA 8-2 (1-by-2 layout).
fig, axs = plt.subplots(1, 2, layout="constrained")

# L03, p. 29, Example 5, lines 9-14 and 17-23: plot, axis labels, title, grid, legend and show.
# L03, pp. 10-11: line styles; pp. 19-20: legend placement; pp. 22-23: math labels.
axs[0].plot(theta, y1, "b-", lw=2, label=r"$y_1(\theta)=3\sin(\theta)$")
axs[0].plot(theta, y2, "r--", lw=2, label=r"$y_2(\theta)=7\cos(\theta)$")
axs[0].set_title("Sinusoidal Functions\n(Write to txt)", color="blue", fontweight="bold", fontsize=11)
axs[0].set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
axs[0].set_ylabel("Distance (y) [cm]", color="blue")
axs[0].grid(c="blue", ls=":", lw=0.5)
axs[0].legend(loc="lower left", fontsize=8)

axs[1].plot(theta_r, y1_r, "b-", lw=2, label=r"$y_1(\theta)$")
axs[1].plot(theta_r, y2_r, "r--", lw=2, label=r"$y_2(\theta)$")
axs[1].set_title("Sinusoidal Functions\n(Read from txt)", color="blue", fontweight="bold", fontsize=11)
axs[1].set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
axs[1].set_ylabel("Distance (y) [cm]", color="blue")
axs[1].grid(c="blue", ls=":", lw=0.5)
axs[1].legend(loc="lower left", fontsize=8)
fig.savefig('HW8_1.png', dpi=160)
plt.close(fig)
