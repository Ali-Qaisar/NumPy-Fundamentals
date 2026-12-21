"Access elements and slice both 1D and 2D arrays."
import numpy as np

readings = np.array([18, 20, 23, 26, 24, 21])
print("First reading:", readings[0])
print("Last reading:", readings[-1])
print("Indices 1 through 3:", readings[1:4])
print("Every other reading:", readings[::2])

grid = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print("Second row, third column:", grid[1, 2])
print("Second column:", grid[:, 1])
print("First two rows, last two columns:")
print(grid[:2, 1:])