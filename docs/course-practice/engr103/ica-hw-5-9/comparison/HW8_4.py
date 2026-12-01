# Lecture references (original excerpts and page images are on the study page):
# L08, PDF pages 41, 44.
# L03, PDF pages 29, 32, 33.
# L02, PDF pages 29, 58.
# Assignment formulas/parameters: HW 8, p. 4; adapted from ICA 8.4.
# '''
# Name: Tong Su
# Date: 2026-11-23
# ENGR 103 - ICA 8-4
# Write each voltage to a separate Excel sheet and plot both readbacks.
# '''
'''
Name: Tong Su
Date: 2026-11-25
ENGR 103 - HW 8-4
Use filewriteexcelm and one ExcelWriter to save theta with each curve on its own
worksheet in sinusoidal_4.xlsx, naming the sheets y1(theta) and y2(theta).
Use filereadexcelm to read both sheets, then plot the original curves together
across the top and each worksheet's curve in a separate subplot below.
'''
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# # Write one voltage per sheet in the same workbook (L08, pp. 40-41).
# Use one ExcelWriter to put each curve and its angles on a separate sheet (L08, pp. 40-41 and ICA 8-4).
# def file_write_excel_mult(filename, sheetname1, sheetname2, t, v1, v2):
def filewriteexcelm(filename, sheetname1, sheetname2, theta, y1, y2):
    # data1 = pd.DataFrame({'t': t, 'v1': v1})
    # data2 = pd.DataFrame({'t': t, 'v2': v2})
    data_y1 = {'theta': theta, 'y1': y1}
    data_y2 = {'theta': theta, 'y2': y2}
    df_y1 = pd.DataFrame(data_y1)
    df_y2 = pd.DataFrame(data_y2)
    with pd.ExcelWriter(filename) as writer:
        # data1.to_excel(writer, sheet_name=sheetname1, index=False)
        # data2.to_excel(writer, sheet_name=sheetname2, index=False)
# # Read both sheets and extract the voltage arrays (L08, pp. 43-44; to_numpy() added to return arrays).
        df_y1.to_excel(writer, sheet_name=sheetname1, index=False)
        df_y2.to_excel(writer, sheet_name=sheetname2, index=False)


# Read each named sheet and extract its columns (L08, pp. 43-44; to_numpy() added to return arrays and ICA 8-4).
# def file_read_excel_mult(filename, sheetname1, sheetname2):
def filereadexcelm(filename, sheetname1, sheetname2):
    # data1 = pd.read_excel(filename, sheet_name=sheetname1)
    # data2 = pd.read_excel(filename, sheet_name=sheetname2)
    df3 = pd.read_excel(filename, sheet_name=sheetname1)
    df4 = pd.read_excel(filename, sheet_name=sheetname2)
    theta_r = df3['theta'].to_numpy()
    y1_r = df3['y1'].to_numpy()
    y2_r = df4['y2'].to_numpy()
    # return data1['t'].to_numpy(), data1['v1'].to_numpy(), data2['v2'].to_numpy()
    return theta_r, y1_r, y2_r


# # Sample both voltage signals over time (L02, pp. 29, 58).
# t = np.linspace(0, 0.1, 41)
# v1 = 8 * np.cos(80 * t + np.deg2rad(-35))
# v2 = 12 * np.sin(80 * t + np.deg2rad(65))
# # Write the data, read it back and check the returned values.
# file_write_excel_mult('voltages5.xlsx', 'Signal1', 'Signal2', t, v1, v2)
# t1, v11, v21 = file_read_excel_mult('voltages5.xlsx', 'Signal1', 'Signal2')
# assert np.allclose(t, t1) and np.allclose(v1, v11) and np.allclose(v2, v21)
# # Plot the original signals alongside the saved data (L03, pp. 29, 32-33).
# ICA 8-4 uses linspace, sin and cos (L02, pp. 29, 58); HW 8-4, p. 4 gives the range, 100 samples and both formulas.
theta = np.linspace(0, 4 * np.pi, 100)
y1 = 3 * np.sin(theta)
y2 = 7 * np.cos(theta)

# ICA 8-4: write the data, then unpack the three returned arrays. HW 8-4, p. 4 specifies the workbook and sheet names.
filewriteexcelm('sinusoidal_4.xlsx', 'y1(theta)', 'y2(theta)', theta, y1, y2)
theta_r, y1_r, y2_r = filereadexcelm('sinusoidal_4.xlsx', 'y1(theta)', 'y2(theta)')

# Spanning subplot: L03, p. 32 and ICA 8-4; the top panel spans columns 1 and 2.
fig = plt.figure(constrained_layout=True)
# ax1 = plt.subplot(2, 2, (1, 3))
ax1 = plt.subplot(2, 2, (1, 2))
# ax2 = plt.subplot(2, 2, 2)
ax2 = plt.subplot(2, 2, 3)
ax3 = plt.subplot(2, 2, 4)

# plt.suptitle("ENGR103_ICA8_4", fontweight="bold")
# L03, p. 29, Example 5, lines 9-14 and 17-23: plot, axis labels, title, grid, legend and show.
# L03, pp. 10-11: line styles; pp. 19-20: legend placement; pp. 22-23: math labels.
# ax1.plot(t, v1, "r-", lw=2, label=r"$v_1(t) = 8 \cos(80\,t - 35^\circ)$ V")
ax1.plot(theta, y1, "b-", lw=2, label=r"$y_1(\theta)$")
# ax1.plot(t, v2, "b--", lw=2, label=r"$v_2(t) = 12 \sin(80\,t + 65^\circ)$ V")
ax1.plot(theta, y2, "r--", lw=2, label=r"$y_2(\theta)$")
# ax1.set_title("AC Voltages (Excel Write)", color="blue", fontweight="bold", fontsize=11)
ax1.set_title("Sinusoidal Functions (Write to Excel)", color="blue", fontweight="bold", fontsize=11)
# ax1.set_xlabel("Time (t) [sec]", color="blue")
ax1.set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
# ax1.set_ylabel("Voltage (v) [volts]", color="blue")
ax1.set_ylabel("Distance (y) [cm]", color="blue")
ax1.grid(c="blue", ls=":", lw=0.5)
# ax1.legend(loc="lower right", fontsize=8)
ax1.legend(loc="lower left", fontsize=8)

# ax2.plot(t1, v11, "r-", lw=2, label=r"$v_1(t)$ V")
ax2.plot(theta_r, y1_r, "b-", lw=2, label=r"$y_1(\theta)$")
# ax2.set_title("AC Voltages (Excel Read\nvoltages5.xlsx)", color="blue", fontweight="bold", fontsize=11)
ax2.set_title("Sinusoidal (Read from Excel)", color="blue", fontweight="bold", fontsize=11)
# ax2.set_xlabel("Time (t) [sec]", color="blue")
ax2.set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
# ax2.set_ylabel("Voltage (v) [volts]", color="blue")
ax2.set_ylabel("Distance (y) [cm]", color="blue")
ax2.grid(c="blue", ls=":", lw=0.5)
# ax2.legend(loc="lower right", fontsize=8)
ax2.legend(loc="lower left", fontsize=8)

# ax3.plot(t1, v21, "b--", lw=2, label=r"$v_2(t)$ V")
ax3.plot(theta_r, y2_r, "r--", lw=2, label=r"$y_2(\theta)$")
# ax3.set_title("AC Voltages (Excel Read\nvoltages5.xlsx)", color="blue", fontweight="bold", fontsize=11)
ax3.set_title("Sinusoidal (Read from Excel)", color="blue", fontweight="bold", fontsize=11)
# ax3.set_xlabel("Time (t) [sec]", color="blue")
ax3.set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
# ax3.set_ylabel("Voltage (v) [volts]", color="blue")
ax3.set_ylabel("Distance (y) [cm]", color="blue")
ax3.grid(c="blue", ls=":", lw=0.5)
# ax3.legend(loc="lower right", fontsize=8)
ax3.legend(loc="lower left", fontsize=8)
# fig.savefig('ICA8_4.png', dpi=160)
fig.savefig('HW8_4.png', dpi=160)
# plt.show()
plt.close(fig)
