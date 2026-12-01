# Lecture references (original excerpts and page images are on the study page):
# L08, PDF pages 39, 43, 44.
# L08, PDF pages 35.
# L02, PDF pages 29, 58.
# L03, PDF pages 29, 32, 33.
# Assignment formulas/parameters: HW 8, p. 3; adapted from ICA 8.3.
'''
Name: Tong Su
Date: 2026-11-25
ENGR 103 - HW 8-3
Use filewriteexcel to write theta, y1 and y2 together on one named worksheet
in sinusoidal_3.xlsx using to_excel(). Use filereadexcel to read that sheet by
name and return three NumPy arrays, then plot the original curves on the left
and both curves from the worksheet on the right.
'''
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# Save all three columns together on one Excel sheet named Sim_Data (L08, pp. 38-39 and ICA 8-3).
def filewriteexcel(filename, sheetname, theta, y1, y2):
    data = {'theta': theta, 'y1': y1, 'y2': y2}
    df1 = pd.DataFrame(data)
    df1.to_excel(filename, sheet_name=sheetname, index=False)


# Read that sheet by name to recover both curves for the right subplot (L08, pp. 43-44; to_numpy() added to return arrays and ICA 8-3).
def filereadexcel(filename, sheetname):
    df2 = pd.read_excel(filename, sheet_name=sheetname)
    theta_r = df2['theta'].to_numpy()
    y1_r = df2['y1'].to_numpy()
    y2_r = df2['y2'].to_numpy()
    return theta_r, y1_r, y2_r


# ICA 8-3 uses linspace, sin and cos (L02, pp. 29, 58); HW 8-3, p. 3 gives the range, 100 samples and both formulas.
theta = np.linspace(0, 4 * np.pi, 100)
y1 = 3 * np.sin(theta)
y2 = 7 * np.cos(theta)

# ICA 8-3: write the data, then unpack the three returned arrays. HW 8-3, p. 3 specifies the workbook filename.
filewriteexcel('sinusoidal_3.xlsx', 'Sim_Data', theta, y1, y2)
theta_r, y1_r, y2_r = filereadexcel('sinusoidal_3.xlsx', 'Sim_Data')

# One row of two axes: L03, p. 28 (plt.subplots) and ICA 8-3 (1-by-2 layout).
fig, axs = plt.subplots(1, 2, layout="constrained")

# L03, p. 29, Example 5, lines 9-14 and 17-23: plot, axis labels, title, grid, legend and show.
# L03, pp. 10-11: line styles; pp. 19-20: legend placement; pp. 22-23: math labels.
axs[0].plot(theta, y1, "b-", lw=2, label=r"$y_1(\theta)$")
axs[0].plot(theta, y2, "r--", lw=2, label=r"$y_2(\theta)$")
axs[0].set_title("Sinusoidal Functions\n(Write to Excel)", color="blue", fontweight="bold", fontsize=11)
axs[0].set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
axs[0].set_ylabel("Distance (y) [cm]", color="blue")
axs[0].grid(c="blue", ls=":", lw=0.5)
axs[0].legend(loc="lower left", fontsize=8)

axs[1].plot(theta_r, y1_r, "b-", lw=2, label=r"$y_1(\theta)$")
axs[1].plot(theta_r, y2_r, "r--", lw=2, label=r"$y_2(\theta)$")
axs[1].set_title("Sinusoidal Functions\n(Read from Excel)", color="blue", fontweight="bold", fontsize=11)
axs[1].set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
axs[1].set_ylabel("Distance (y) [cm]", color="blue")
axs[1].grid(c="blue", ls=":", lw=0.5)
axs[1].legend(loc="lower left", fontsize=8)
fig.savefig('HW8_3.png', dpi=160)
plt.close(fig)
