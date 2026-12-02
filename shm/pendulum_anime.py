import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.integrate import solve_ivp

g = 9.81
L = 1.0

print("Program started")
def pendulum(t, y):
    theta, omega = y
    return [omega, -(g/L)*np.sin(theta)]

theta0 = np.pi/4
omega0 = 0

t_eval = np.linspace(0, 10, 300)

sol = solve_ivp(
    pendulum,
    (0, 10),
    [theta0, omega0],
    t_eval=t_eval
)

print("ODE solved")
print(sol.y.shape)

theta = sol.y[0]

x = L*np.sin(theta)
y = -L*np.cos(theta)

fig, ax = plt.subplots(figsize=(5,5))

ax.set_xlim(-1.2,1.2)
ax.set_ylim(-1.2,0.2)

line, = ax.plot([], [], 'b-', lw=2)
bob, = ax.plot([], [], 'ro', markersize=12)

def update(i):

    line.set_data([0,x[i]],[0,y[i]])
    bob.set_data([x[i]],[y[i]])

    return line,bob

ani = FuncAnimation(
    fig,
    update,
    frames=len(t_eval),
    interval=30,
    blit=True
)

ani.save("pendulum_animation.gif", writer="pillow")
plt.show()