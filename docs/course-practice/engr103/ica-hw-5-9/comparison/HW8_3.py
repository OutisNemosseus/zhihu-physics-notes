'''
Name: Tong Su
Date: 2026-12-03
ENGR 103 - HW 8-3
Write the two sinusoidal functions to one Excel sheet and plot the data read back.
'''
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# Write the data columns to one named sheet (L08, pp. 38-39).
# def file_write_excel(filename, sheetname, t, v1, v2):
def filewriteexcel(filename, sheetname, theta, y1, y2):
    data = pd.DataFrame({'theta': theta, 'y1': y1, 'y2': y2})
    data.to_excel(filename, sheet_name=sheetname, index=False)


# Read the sheet columns into NumPy arrays (L08, pp. 43-44; to_numpy() added to return arrays).
# def file_read_excel(filename, sheetname):
def filereadexcel(filename, sheetname):
    data = pd.read_excel(filename, sheet_name=sheetname)
    return data['theta'].to_numpy(), data['y1'].to_numpy(), data['y2'].to_numpy()


# Sample both signals (L02, pp. 29, 58).
# t = np.linspace(0, 0.1, 41)
theta = np.linspace(0, 4 * np.pi, 100)
# v1 = 8 * np.cos(80 * t + np.deg2rad(-35))
y1 = 3 * np.sin(theta)
# v2 = 12 * np.sin(80 * t + np.deg2rad(65))
y2 = 7 * np.cos(theta)

# Write the data, read it back and check the returned values.
filewriteexcel('sinusoidal_3.xlsx', 'Sim_Data', theta, y1, y2)
theta_r, y1_r, y2_r = filereadexcel('sinusoidal_3.xlsx', 'Sim_Data')
assert np.allclose(theta, theta_r) and np.allclose(y1, y1_r) and np.allclose(y2, y2_r)


# Plot the original signals alongside the saved data (L03, pp. 28-29, 33).
fig, axs = plt.subplots(1, 2, layout="constrained")
plt.suptitle("ENGR103_HW8_3", fontweight="bold")

axs[0].plot(theta, y1, "b-", lw=2, label=r"$y_1(\theta) = 3 \sin(\theta)$")
axs[0].plot(theta, y2, "r--", lw=2, label=r"$y_2(\theta) = 7 \cos(\theta)$")
axs[0].set_title("Sinusoidal Functions (Excel Write)", color="blue", fontweight="bold", fontsize=11)
axs[0].set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
axs[0].set_ylabel("Distance (y) [cm]", color="blue")
axs[0].grid(c="blue", ls=":", lw=0.5)
axs[0].legend(loc="lower right", fontsize=8)

axs[1].plot(theta_r, y1_r, "b-", lw=2, label=r"$y_1(\theta)$")
axs[1].plot(theta_r, y2_r, "r--", lw=2, label=r"$y_2(\theta)$")
axs[1].set_title("Sinusoidal Functions (Excel Read\nsinusoidal_3.xlsx)", color="blue", fontweight="bold", fontsize=11)
axs[1].set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
axs[1].set_ylabel("Distance (y) [cm]", color="blue")
axs[1].grid(c="blue", ls=":", lw=0.5)
axs[1].legend(loc="lower right", fontsize=8)
fig.savefig('HW8_3.png', dpi=160)
plt.show()
