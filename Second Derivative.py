import numpy as np
import matplotlib.pyplot as plt

# Create x values
x = np.linspace(0, 2*np.pi, 100)

# Original function
y = np.sin(x)

# First derivative
dy = np.gradient(y, x)

# Second derivative
d2y = np.gradient(dy, x)

# Plot
plt.figure(figsize=(10,6))

plt.plot(x, y, label='sin(x)')
plt.plot(x, d2y, label='Second Derivative')

plt.title("Function and Numerical Second Derivative")

plt.xlabel("x")
plt.ylabel("Value")

plt.legend()
plt.grid()

plt.show()
