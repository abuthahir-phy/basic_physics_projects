import numpy as np
import matplotlib.pyplot as plt

# Parameters
A = 2        # Amplitude
omega = 3    # Angular frequency

# Time array
t = np.linspace(0, 10, 1000)

# SHM equation
x = A * np.cos(omega * t)

# Plot
plt.figure(figsize=(8,4))
plt.plot(t, x)

plt.title("Simple Harmonic Motion")
plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.grid(True)

plt.savefig("shm_graph.png", dpi=300)
plt.show()