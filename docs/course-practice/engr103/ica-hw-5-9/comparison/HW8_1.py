# Lecture references (original excerpts and page images are on the study page):
# L08, PDF pages 18.
# L08, PDF pages 21, 22, 23.
# L02, PDF pages 29, 58.
# L03, PDF pages 29, 32, 33.
# Assignment formulas/parameters: HW 8, p. 1; adapted from ICA 8.1.
# '''
# Name: Tong Su
# Date: 2026-11-23
# ENGR 103 - ICA 8-1
# Write and read AC voltages in two text files with different precision.
# '''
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


# # Write a header and formatted voltage rows (L08, pp. 10-14).
# Write each row with a comma and a space, using five decimal places for HW 8-1 (L08, pp. 12-13, 18 and ICA 8-1).
# def file_write1(filename, t, v1, v2):
def filewrite(filename, theta, y1, y2):
    # f = open(filename, 'w')
    # f.write('t, v1, v2\n')
    # for i in range(len(t)):
        # f.write(f'{t[i]:.3f}, {v1[i]:.3f}, {v2[i]:.3f}\n')
    # f.close()
# # Write the voltage rows using a context manager (L08, p. 18).
# def file_write2(filename, t, v1, v2):
    with open(filename, 'w') as f:
        # f.write('t, v1, v2\n')
        f.write('theta, y1, y2\n')
        # for i in range(len(t)):
        for i in range(len(theta)):
            # f.write(f'{t[i]}, {v1[i]}, {v2[i]}\n')
            f.write(f'{theta[i]:.5f}, {y1[i]:.5f}, {y2[i]:.5f}\n')


# # Read text rows into three NumPy arrays (L08, pp. 20-24, and L02, p. 24).
# Skip the text header, split each row and convert its three fields to floats (L08, pp. 20-23 and ICA 8-1).
# def file_read(filename):
def fileread(filename):
    with open(filename, 'r') as f:
        header = f.readline().strip()
        lines = f.readlines()
    # t = np.zeros(len(lines))
    # v1 = np.zeros(len(lines))
    # v2 = np.zeros(len(lines))
    theta_r = np.zeros(len(lines))
    y1_r = np.zeros(len(lines))
    y2_r = np.zeros(len(lines))
    for i, line in enumerate(lines):
        # values = line.strip().split(',')
        # t[i] = float(values[0])
        # v1[i] = float(values[1])
        # v2[i] = float(values[2])
        line_strings = line.strip().split(', ')
        theta_r[i] = float(line_strings[0])
        y1_r[i] = float(line_strings[1])
        y2_r[i] = float(line_strings[2])
    # return t, v1, v2
    return theta_r, y1_r, y2_r


# # Sample both voltage signals over time (L02, pp. 29, 58).
# t = np.linspace(0, 0.1, 41)
# v1 = 8 * np.cos(80 * t + np.deg2rad(-35))
# v2 = 12 * np.sin(80 * t + np.deg2rad(65))
# # Write the data, read it back and check the returned values.
# file_write1('voltages1.txt', t, v1, v2)
# file_write2('voltages2.txt', t, v1, v2)
# t1, v11, v21 = file_read('voltages1.txt')
# t2, v12, v22 = file_read('voltages2.txt')
# assert np.allclose(v1, v11, atol=0.0005, rtol=0)
# assert np.allclose(v1, v12)
# assert np.allclose(v2, v22)
# # Plot the original signals alongside the saved data (L03, pp. 29, 32-33).
# ICA 8-1 uses linspace, sin and cos (L02, pp. 29, 58); HW 8-1, p. 1 gives the range, 100 samples and both formulas.
theta = np.linspace(0, 4 * np.pi, 100)
y1 = 3 * np.sin(theta)
y2 = 7 * np.cos(theta)

# ICA 8-1: write the data, then unpack the three returned arrays. HW 8-1, p. 1 specifies the text filename.
filewrite('sinusoidal_1.txt', theta, y1, y2)
theta_r, y1_r, y2_r = fileread('sinusoidal_1.txt')

# One row of two axes: L03, p. 28 (plt.subplots) and ICA 8-2 (1-by-2 layout).
# fig = plt.figure(constrained_layout=True)
fig, axs = plt.subplots(1, 2, layout="constrained")

# ax1 = plt.subplot(2, 2, (1, 3))
# ax2 = plt.subplot(2, 2, 2)
# ax3 = plt.subplot(2, 2, 4)
# plt.suptitle("ENGR103_ICA8_1", fontweight="bold")
# ax1.plot(t, v1, "r-", lw=2, label=r"$v_1(t) = 8 \cos(80\,t - 35^\circ)$ V")
# ax1.plot(t, v2, "b--", lw=2, label=r"$v_2(t) = 12 \sin(80\,t + 65^\circ)$ V")
# ax1.set_title("AC Voltages (Write to txt)", color="blue", fontweight="bold", fontsize=11)
# ax1.set_xlabel("Time (t) [sec]", color="blue")
# ax1.set_ylabel("Voltage (v) [volts]", color="blue")
# ax1.grid(c="blue", ls=":", lw=0.5)
# ax1.legend(loc="lower left", fontsize=8)
# ax2.plot(t1, v11, "r-", lw=2, label=r"$v_1(t)$ V")
# ax2.plot(t1, v21, "b--", lw=2, label=r"$v_2(t)$ V")
# ax2.set_title("AC Voltages (voltages1.txt)", color="blue", fontweight="bold", fontsize=11)
# ax2.set_xlabel("Time (t) [sec]", color="blue")
# ax2.set_ylabel("Voltage (v) [volts]", color="blue")
# ax2.grid(c="blue", ls=":", lw=0.5)
# ax2.legend(loc="lower left", fontsize=8)
# ax3.plot(t2, v12, "r-", lw=2, label=r"$v_1(t)$ V")
# ax3.plot(t2, v22, "b--", lw=2, label=r"$v_2(t)$ V")
# ax3.set_title("AC Voltages (voltages2.txt)", color="blue", fontweight="bold", fontsize=11)
# ax3.set_xlabel("Time (t) [sec]", color="blue")
# ax3.set_ylabel("Voltage (v) [volts]", color="blue")
# ax3.grid(c="blue", ls=":", lw=0.5)
# ax3.legend(loc="lower left", fontsize=8)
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
# fig.savefig('ICA8_1.png', dpi=160)
fig.savefig('HW8_1.png', dpi=160)
# plt.show()
plt.close(fig)
