"Create arrays with zeros, ones, arange, and linspace."
import numpy as np

print("Zeros:")
print(np.zeros((2, 3), dtype=int))
print("Ones:")
print(np.ones((2, 3), dtype=int))

# arange uses a step and excludes the stop for these integer inputs.
print("Step of 2:", np.arange(0, 10, 2))

# linspace uses a number of samples and includes the endpoint by default.
print("Five samples:", np.linspace(0, 10, num=5))