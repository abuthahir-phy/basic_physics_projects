import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Constants
g = 9.81
L = 1.0

# Differential equations
def pendulum(t, y):
    theta, omega = y

    dtheta_dt = omega
    domega_dt = -(g/L)*np.sin(theta)

    return [dtheta_dt, domega_dt]

# Initial conditions
theta0 = np.pi/4      # 45 degrees
omega0 = 0

# Time interval
t_span = (0, 10)

# Times where solution is evaluated
t_eval = np.linspace(0, 10, 1000)

# Solve ODE
sol = solve_ivp(
    pendulum,
    t_span,
    [theta0, omega0],
    t_eval=t_eval
)

# Plot angle vs time
plt.figure(figsize=(8,4))
plt.plot(sol.t, sol.y[0])

plt.title("Pendulum Motion")
plt.xlabel("Time (s)")
plt.ylabel("Angle (rad)")
plt.grid()

plt.show()