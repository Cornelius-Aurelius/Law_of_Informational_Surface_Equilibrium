# Informational Surface Equilibrium Verification (vOmega Law 42)
# ASCII-safe simulation verifying boundary flux -> 0 at equilibrium.

import numpy as np

# Domain
N = 400
L = 1.0
x = np.linspace(0, L, N, endpoint=False)
dx = x[1] - x[0]

# Diffusion coefficient
D = 0.2
dt = 0.25 * dx * dx / D

# Initial profile (non-equilibrium)
p = np.sin(2 * np.pi * x) + 0.5 * np.cos(6 * np.pi * x)
p = p - p.min()
p = p + 1e-6
p /= np.sum(p) * dx

def lap(f):
    return (np.roll(f, -1) - 2*f + np.roll(f, 1)) / dx**2

def flux(f):
    return -D * (np.roll(f, -1) - np.roll(f, 1)) / (2*dx)

flux_history_left = []
flux_history_right = []

for _ in range(600):
    J = flux(p)
    flux_history_left.append(J[0])
    flux_history_right.append(J[-1])
    p = p + dt * D * lap(p)
    p = np.clip(p, 1e-12, None)
    p /= np.sum(p) * dx

with open('/mnt/data/informational_surface_equilibrium.py', 'w') as f:
    f.write(code)

print('Left boundary flux final:', flux_history_left[-1])
print('Right boundary flux final:', flux_history_right[-1])
