'''
Name: Tong Su
Date: 2026-11-23
ENGR 103 - ICA 8-1
Write and read AC voltages in two text files with different precision.
'''
import numpy as np
import matplotlib.pyplot as plt


# Write a header and formatted voltage rows (L08, pp. 10-14).
def file_write1(filename, t, v1, v2):
    f = open(filename, 'w')
    f.write('t, v1, v2\n')
    for i in range(len(t)):
        f.write(f'{t[i]:.3f}, {v1[i]:.3f}, {v2[i]:.3f}\n')
    f.close()


# Write the voltage rows using a context manager (L08, p. 18).
def file_write2(filename, t, v1, v2):
    with open(filename, 'w') as f:
        f.write('t, v1, v2\n')
        for i in range(len(t)):
            f.write(f'{t[i]}, {v1[i]}, {v2[i]}\n')


# Read text rows into three NumPy arrays (L08, pp. 20-24, and L02, p. 24).
def file_read(filename):
    with open(filename, 'r') as f:
        header = f.readline().strip()
        lines = f.readlines()

    t = np.zeros(len(lines))
    v1 = np.zeros(len(lines))
    v2 = np.zeros(len(lines))
    for i, line in enumerate(lines):
        values = line.strip().split(',')
        t[i] = float(values[0])
        v1[i] = float(values[1])
        v2[i] = float(values[2])
    return t, v1, v2


# Sample both voltage signals over time (L02, pp. 29, 58).
t = np.linspace(0, 0.1, 41)
v1 = 8 * np.cos(80 * t + np.deg2rad(-35))
v2 = 12 * np.sin(80 * t + np.deg2rad(65))

# Write the data, read it back and check the returned values.
file_write1('voltages1.txt', t, v1, v2)
file_write2('voltages2.txt', t, v1, v2)
t1, v11, v21 = file_read('voltages1.txt')
t2, v12, v22 = file_read('voltages2.txt')
assert np.allclose(v1, v11, atol=0.0005, rtol=0)
assert np.allclose(v1, v12)
assert np.allclose(v2, v22)


# Plot the original signals alongside the saved data (L03, pp. 29, 32-33).
fig = plt.figure(constrained_layout=True)
ax1 = plt.subplot(2, 2, (1, 3))
ax2 = plt.subplot(2, 2, 2)
ax3 = plt.subplot(2, 2, 4)
plt.suptitle("ENGR103_ICA8_1", fontweight="bold")

ax1.plot(t, v1, "r-", lw=2, label=r"$v_1(t) = 8 \cos(80\,t - 35^\circ)$ V")
ax1.plot(t, v2, "b--", lw=2, label=r"$v_2(t) = 12 \sin(80\,t + 65^\circ)$ V")
ax1.set_title("AC Voltages (Write to txt)", color="blue", fontweight="bold", fontsize=11)
ax1.set_xlabel("Time (t) [sec]", color="blue")
ax1.set_ylabel("Voltage (v) [volts]", color="blue")
ax1.grid(c="blue", ls=":", lw=0.5)
ax1.legend(loc="lower left", fontsize=8)

ax2.plot(t1, v11, "r-", lw=2, label=r"$v_1(t)$ V")
ax2.plot(t1, v21, "b--", lw=2, label=r"$v_2(t)$ V")
ax2.set_title("AC Voltages (voltages1.txt)", color="blue", fontweight="bold", fontsize=11)
ax2.set_xlabel("Time (t) [sec]", color="blue")
ax2.set_ylabel("Voltage (v) [volts]", color="blue")
ax2.grid(c="blue", ls=":", lw=0.5)
ax2.legend(loc="lower left", fontsize=8)

ax3.plot(t2, v12, "r-", lw=2, label=r"$v_1(t)$ V")
ax3.plot(t2, v22, "b--", lw=2, label=r"$v_2(t)$ V")
ax3.set_title("AC Voltages (voltages2.txt)", color="blue", fontweight="bold", fontsize=11)
ax3.set_xlabel("Time (t) [sec]", color="blue")
ax3.set_ylabel("Voltage (v) [volts]", color="blue")
ax3.grid(c="blue", ls=":", lw=0.5)
ax3.legend(loc="lower left", fontsize=8)
fig.savefig('ICA8_1.png', dpi=160)
plt.close(fig)
