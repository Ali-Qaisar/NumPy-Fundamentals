"Practice vector dot products and matrix multiplication."
import numpy as np

features = np.array([2, 4, 6])
weights = np.array([3, 2, 1])
print("Vector dot with np.dot:", np.dot(features, weights))
print("Vector dot with @:", features @ weights)

a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([[1, 0], [0, 1], [1, 1]])
product = a @ b
print("Matrix product shape:", product.shape)
print(product)
print("np.dot matches @ for these 2D arrays:", np.array_equal(np.dot(a, b), product))
# The inner dimensions match: (2, 3) @ (3, 2) -> (2, 2).