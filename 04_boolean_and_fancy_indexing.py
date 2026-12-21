"Select values using a condition or a list of integer indices."
import numpy as np

scores = np.array([48, 72, 95, 64, 80, 55])
mask = (scores >= 60) & (scores <= 80)
print("Boolean mask:", mask)
print("Scores from 60 to 80:", scores[mask])

# Fancy indexing selects positions in the order you specify.
print("Scores at indices 4, 0, 2:", scores[[4, 0, 2]])

points = np.array([[2, 5], [4, 7], [6, 9]])
print("Last and first rows:")
print(points[[2, 0]])

# Two equally long index lists pick pairs: (0, 1) and (2, 0).
print("Two individual cells:", points[[0, 2], [1, 0]])