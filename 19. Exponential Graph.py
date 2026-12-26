import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2, 2, 100)

y = np.exp(x)

plt.plot(x, y)
plt.xlabel("x")
plt.ylabel("y = e^x")
plt.title("Exponential Graph")

plt.savefig("19. Graph.png")
