"Compare stacking and concatenation, then split an array."
import numpy as np

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
blocks = (a, b)
rows = np.vstack(blocks)
cols = np.hstack(blocks)
print("Vertical stack:\n", rows, sep="")
print("Horizontal stack:\n", cols, sep="")
print("Row concatenate matches vstack:", np.array_equal(np.concatenate(blocks, axis=0), rows))
print("Column concatenate matches hstack:", np.array_equal(np.concatenate(blocks, axis=1), cols))

first, second = np.split(rows, 2, axis=0)
print("First row block:\n", first, sep="")
print("Second row block:\n", second, sep="")
print("Split a 1D array:", [part.tolist() for part in np.split(np.arange(6), 3)])