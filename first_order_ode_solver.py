import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

# 1. Define the system model function (y comes first, then t)
def model(y, t, k):
    dydt = -k * y
    return dydt

# 2. Set the initial condition
y0 = 5

# 3. Create the time array (0 to 20 seconds)
t = np.linspace(0, 20, 100)

# 4. Set extra arguments/constants
k = 0.3

# 5. Solve the ODE
solution = odeint(model, y0, t, args=(k,))

# 6. Plot the results
plt.plot(t, solution, label="y(t)")
plt.xlabel("Time (t)")
plt.ylabel("y")
plt.title("First-Order Differential Equation Solution")
plt.grid(True)
plt.legend()
plt.show()
