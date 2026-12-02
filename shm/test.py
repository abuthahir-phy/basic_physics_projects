from scipy.integrate import solve_ivp

def f(t, y):
    return -y

sol = solve_ivp(f, (0, 5), [1])

print("SciPy works")
print(sol.y)