# Lecture references (original excerpts and page images are on the study page):
# L08, PDF pages 32.
# L08, PDF pages 35.
# L02, PDF pages 29, 58.
# L03, PDF pages 29, 32, 33.
# Assignment formulas/parameters: HW 8, p. 2; adapted from ICA 8.2.
'''
Name: Tong Su
Date: 2026-11-25
ENGR 103 - HW 8-2
Use filewritecsv to build a pandas DataFrame with columns theta, y1 and y2 for
100 angles from 0 to 4*pi and save it to sinusoidal_2.csv with to_csv().
Use filereadcsv and read_csv() to return the three columns as NumPy arrays, then
plot the original curves and the CSV readback side by side.
'''
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# Write theta, y1 and y2 as labeled CSV columns with no index column (L08, pp. 30-32 and ICA 8-2).
def filewritecsv(filename, theta, y1, y2):
    data = {'theta': theta, 'y1': y1, 'y2': y2}
    df1 = pd.DataFrame(data)
    df1.to_csv(filename, index=False)


# Read the CSV by column name and convert each column to a NumPy array (L08, pp. 34-36 and ICA 8-2).
def filereadcsv(filename):
    df2 = pd.read_csv(filename)
    theta_r = df2['theta'].to_numpy()
    y1_r = df2['y1'].to_numpy()
    y2_r = df2['y2'].to_numpy()
    return theta_r, y1_r, y2_r


# ICA 8-2 uses linspace, sin and cos (L02, pp. 29, 58); HW 8-2, p. 2 gives the range, 100 samples and both formulas.
theta = np.linspace(0, 4 * np.pi, 100)
y1 = 3 * np.sin(theta)
y2 = 7 * np.cos(theta)

# ICA 8-2: write the data, then unpack the three returned arrays. HW 8-2, p. 2 specifies the CSV filename.
filewritecsv('sinusoidal_2.csv', theta, y1, y2)
theta_r, y1_r, y2_r = filereadcsv('sinusoidal_2.csv')

# One row of two axes: L03, p. 28 (plt.subplots) and ICA 8-2 (1-by-2 layout).
fig, axs = plt.subplots(1, 2, layout="constrained")

# L03, p. 29, Example 5, lines 9-14 and 17-23: plot, axis labels, title, grid, legend and show.
# L03, pp. 10-11: line styles; pp. 19-20: legend placement; pp. 22-23: math labels.
axs[0].plot(theta, y1, "b-", lw=2, label=r"$y_1(\theta)$")
axs[0].plot(theta, y2, "r--", lw=2, label=r"$y_2(\theta)$")
axs[0].set_title("Sinusoidal Functions\n(Write to csv)", color="blue", fontweight="bold", fontsize=11)
axs[0].set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
axs[0].set_ylabel("Distance (y) [cm]", color="blue")
axs[0].grid(c="blue", ls=":", lw=0.5)
axs[0].legend(loc="lower left", fontsize=8)

axs[1].plot(theta_r, y1_r, "b-", lw=2, label=r"$y_1(\theta)$")
axs[1].plot(theta_r, y2_r, "r--", lw=2, label=r"$y_2(\theta)$")
axs[1].set_title("Sinusoidal Functions\n(Read from csv)", color="blue", fontweight="bold", fontsize=11)
axs[1].set_xlabel(r"Angle ($\theta$) [rad]", color="blue")
axs[1].set_ylabel("Distance (y) [cm]", color="blue")
axs[1].grid(c="blue", ls=":", lw=0.5)
axs[1].legend(loc="lower left", fontsize=8)
fig.savefig('HW8_2.png', dpi=160)
plt.close(fig)
