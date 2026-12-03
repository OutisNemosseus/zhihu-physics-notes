'''
Name: Tong Su
Date: 2026-12-03
ENGR 103 - HW 8-2
Write the two sinusoidal functions to CSV and plot the data read back.
'''
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# Write the labeled data columns to CSV (L08, pp. 30-32).
# def file_write_csv(filename, t, v1, v2):
def filewritecsv(filename, theta, y1, y2):
    data = pd.DataFrame({'theta': theta, 'y1': y1, 'y2': y2})
    data.to_csv(filename, index=False)


# Read the CSV columns into NumPy arrays (L08, pp. 34-36).
# def file_read_csv(filename):
def filereadcsv(filename):
    data = pd.read_csv(filename)
    return data['theta'].to_numpy(), data['y1'].to_numpy(), data['y2'].to_numpy()


# Sample both signals (L02, pp. 29, 58).
# t = np.linspace(0, 0.1, 41)
theta = np.linspace(0, 4 * np.pi, 100)
# v1 = 8 * np.cos(80 * t + np.deg2rad(-35))
y1 = 3 * np.sin(theta)
# v2 = 12 * np.sin(80 * t + np.deg2rad(65))
y2 = 7 * np.cos(theta)

# Write the data, read it back and check the returned values.
filewritecsv('sinusoidal_2.csv', theta, y1, y2)
theta_r, y1_r, y2_r = filereadcsv('sinusoidal_2.csv')
assert np.allclose(theta, theta_r) and np.allclose(y1, y1_r) and np.allclose(y2, y2_r)


# Plot the original signals alongside the saved data (L03, pp. 28-29, 33).
fig, axs = plt.subplots(1, 2, layout="constrained")
plt.suptitle("ENGR103_HW8_2", fontweight="bold")

axs[0].plot(theta, y1, "b-", lw=2, label=r"$y_1(\theta) = 3 \sin(\theta)$")
axs[0].plot(theta, y2, "r--", lw=2, label=r"$y_2(\theta) = 7 \cos(\theta)$")
axs[0].set_title("Sinusoidal Functions (CSV Write)", color="blue", fontweight="bold", fontsize=11)
axs[0].set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
axs[0].set_ylabel("Distance (y) [cm]", color="blue")
axs[0].grid(c="blue", ls=":", lw=0.5)
axs[0].legend(loc="lower right", fontsize=8)

axs[1].plot(theta_r, y1_r, "b-", lw=2, label=r"$y_1(\theta)$")
axs[1].plot(theta_r, y2_r, "r--", lw=2, label=r"$y_2(\theta)$")
axs[1].set_title("Sinusoidal Functions (CSV Read)", color="blue", fontweight="bold", fontsize=11)
axs[1].set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
axs[1].set_ylabel("Distance (y) [cm]", color="blue")
axs[1].grid(c="blue", ls=":", lw=0.5)
axs[1].legend(loc="lower left", fontsize=8)
fig.savefig('HW8_2.png', dpi=160)
plt.show()
