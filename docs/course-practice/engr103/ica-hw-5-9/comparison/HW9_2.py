'''
For: Tong Su
Date: 2026-12-03
ENGR 103 - HW 9-2 | Prepared with ChatGPT for review.
Source: L09 Engineering Applications, pp. 14-17.
'''
import numpy as np
import matplotlib.pyplot as plt

# L09, p. 17, lines 8-18: sampled function, differences, true derivative.
# N = 10
N = 20
# ts = np.linspace(0, 5, N, endpoint=True)
ts = np.linspace(0, 1, N, endpoint=True)
# xs = 2*(1-np.exp(-ts))
xs = np.sin(2*np.pi*ts)
dx = np.diff(xs)
dt = np.diff(ts)
# deriv = 2*np.exp(-ts)
deriv = 2*np.pi*np.cos(2*np.pi*ts)

# L09, p. 17, line 21; p. 14 defines the forward difference at t_i.
dxdt = dx/dt
# Correction to p. 17, line 22: use the original left-endpoint times.
tdxdt = ts[:-1]

# Plot the charge and current in two panels (HW 9, p. 2).
fig, axs = plt.subplots(2, 1, layout='constrained')
axs[0].plot(ts, xs, 'b-', lw=2, label=r'$y(t)=\sin(2\pi t)$')
axs[0].set_title('Charge Function')
axs[0].set_xlabel('Time (t) [sec]')
axs[0].set_ylabel('Charge y(t) [C]')
axs[0].grid()
axs[0].legend()
axs[1].plot(ts, deriv, 'b-', lw=2, label=r'$i(t)=2\pi\cos(2\pi t)$')
axs[1].plot(tdxdt, dxdt, 'r--', lw=2, label='Approximate i(t)')
axs[1].set_title('Forward Difference Approximation')
axs[1].set_xlabel('Time (t) [sec]')
axs[1].set_ylabel('Current i(t) [A]')
axs[1].grid()
axs[1].legend()
fig.savefig('HW9_2.png', dpi=160)
plt.show()
