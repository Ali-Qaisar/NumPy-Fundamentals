"Change an array's shape and compare views with copies."
import numpy as np

numbers = np.arange(1, 13)
matrix = numbers.reshape(3, 4)
print("Reshaped to", matrix.shape)
print(matrix)
print("Transposed to", matrix.T.shape)
print(matrix.T)

flat_copy = matrix.flatten()
flat_ravel = matrix.ravel()
print("flatten shares memory:", np.shares_memory(matrix, flat_copy))
print("ravel shares memory here:", np.shares_memory(matrix, flat_ravel))

# flatten always copies. ravel returns a view when possible, as it does here.
flat_copy[0] = 99
flat_ravel[1] = 88
print("First row after edits:", matrix[0])