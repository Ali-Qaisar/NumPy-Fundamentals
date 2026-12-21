"Create arrays and inspect what NumPy stores."
import numpy as np

scores = np.array([72, 85, 91], dtype=np.int32)
measurements = np.array([[1.5, 2.0, 3.5], [4.0, 5.5, 6.0]], dtype=np.float64)

for name, array in [("Scores", scores), ("Measurements", measurements)]:
    print(name)
    print(array)
    print("shape:", array.shape)
    print("ndim:", array.ndim)
    print("dtype:", array.dtype)
    print("size:", array.size)