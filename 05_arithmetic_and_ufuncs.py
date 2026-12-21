"Compare element-wise arithmetic and NumPy universal functions."
import numpy as np

a = np.array([4, 9, 16, 25])
b = np.array([2, 3, 4, 5])

print("Add:", a + b)
print("Subtract:", a - b)
print("Multiply:", a * b)
print("Divide:", a / b)

# A ufunc applies an operation element by element.
print("Square roots:", np.sqrt(a))
print("Squares:", np.square(b))
print("Absolute values:", np.abs(np.array([-3, 0, -7, 2])))