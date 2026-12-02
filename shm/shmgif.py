import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

A = 2
omega = 2

fig, ax = plt.subplots(figsize=(8,3))

ax.set_xlim(-2.5,2.5)
ax.set_ylim(-1,1)

particle, = ax.plot([],[],'ro',markersize=12)

def update(frame):

    t = frame/20
    x = A*np.cos(omega*t)

    particle.set_data([x],[0])

    return particle,

ani = FuncAnimation(
    fig,
    update,
    frames=200
)

ani.save(
    "shm.gif",
    writer="pillow",
    fps=30
)

print("GIF created")
