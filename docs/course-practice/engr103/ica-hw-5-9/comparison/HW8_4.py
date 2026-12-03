'''
Name: Tong Su
Date: 2026-12-03
ENGR 103 - HW 8-4
Write each sinusoidal function to a separate Excel sheet and plot both readbacks.
'''
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# Write one signal per sheet in the same workbook (L08, pp. 40-41).
# def file_write_excel_mult(filename, sheetname1, sheetname2, t, v1, v2):
def filewriteexcelm(filename, sheetname1, sheetname2, theta, y1, y2):
    data1 = pd.DataFrame({'theta': theta, 'y1': y1})
    data2 = pd.DataFrame({'theta': theta, 'y2': y2})
    with pd.ExcelWriter(filename) as writer:
        data1.to_excel(writer, sheet_name=sheetname1, index=False)
        data2.to_excel(writer, sheet_name=sheetname2, index=False)


# Read both sheets and extract the data arrays (L08, pp. 43-44; to_numpy() added to return arrays).
# def file_read_excel_mult(filename, sheetname1, sheetname2):
def filereadexcelm(filename, sheetname1, sheetname2):
    data1 = pd.read_excel(filename, sheet_name=sheetname1)
    data2 = pd.read_excel(filename, sheet_name=sheetname2)
    return data1['theta'].to_numpy(), data1['y1'].to_numpy(), data2['y2'].to_numpy()


# Sample both signals (L02, pp. 29, 58).
# t = np.linspace(0, 0.1, 41)
theta = np.linspace(0, 4 * np.pi, 100)
# v1 = 8 * np.cos(80 * t + np.deg2rad(-35))
y1 = 3 * np.sin(theta)
# v2 = 12 * np.sin(80 * t + np.deg2rad(65))
y2 = 7 * np.cos(theta)

# Write the data, read it back and check the returned values.
filewriteexcelm('sinusoidal_4.xlsx', 'y1(theta)', 'y2(theta)', theta, y1, y2)
theta_r, y1_r, y2_r = filereadexcelm('sinusoidal_4.xlsx', 'y1(theta)', 'y2(theta)')
assert np.allclose(theta, theta_r) and np.allclose(y1, y1_r) and np.allclose(y2, y2_r)


# Plot the original signals alongside the saved data (L03, pp. 29, 32-33).
fig = plt.figure(constrained_layout=True)
# ax1 = plt.subplot(2, 2, (1, 3))
ax1 = plt.subplot(2, 2, (1, 2))
ax2 = plt.subplot(2, 2, 3)
ax3 = plt.subplot(2, 2, 4)
plt.suptitle("ENGR103_HW8_4", fontweight="bold")

ax1.plot(theta, y1, "b-", lw=2, label=r"$y_1(\theta) = 3 \sin(\theta)$")
ax1.plot(theta, y2, "r--", lw=2, label=r"$y_2(\theta) = 7 \cos(\theta)$")
ax1.set_title("Sinusoidal Functions (Excel Write)", color="blue", fontweight="bold", fontsize=11)
ax1.set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
ax1.set_ylabel("Distance (y) [cm]", color="blue")
ax1.grid(c="blue", ls=":", lw=0.5)
ax1.legend(loc="lower right", fontsize=8)

ax2.plot(theta_r, y1_r, "b-", lw=2, label=r"$y_1(\theta)$")
ax2.set_title("Sinusoidal Functions (Excel Read\nsinusoidal_4.xlsx)", color="blue", fontweight="bold", fontsize=11)
ax2.set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
ax2.set_ylabel("Distance (y) [cm]", color="blue")
ax2.grid(c="blue", ls=":", lw=0.5)
ax2.legend(loc="lower right", fontsize=8)

ax3.plot(theta_r, y2_r, "r--", lw=2, label=r"$y_2(\theta)$")
ax3.set_title("Sinusoidal Functions (Excel Read\nsinusoidal_4.xlsx)", color="blue", fontweight="bold", fontsize=11)
ax3.set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
ax3.set_ylabel("Distance (y) [cm]", color="blue")
ax3.grid(c="blue", ls=":", lw=0.5)
ax3.legend(loc="lower right", fontsize=8)
fig.savefig('HW8_4.png', dpi=160)
plt.show()
