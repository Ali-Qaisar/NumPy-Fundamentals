"Generate repeatable random data using a seeded NumPy generator."
import numpy as np

rng = np.random.default_rng(42)
print("Random integers from 1 to 6:")
print(rng.integers(1, 7, size=(2, 3)))  # The upper bound is exclusive.

uniform = rng.uniform(low=10.0, high=20.0, size=5)
print("Uniform samples:", np.round(uniform, 2))

normal = rng.normal(loc=0.0, scale=1.0, size=5)
print("Normal samples:", np.round(normal, 2))
print("Normal sample mean:", f"{np.mean(normal):.2f}")

# Use a new generator when you want to repeat the same draw.
first = np.random.default_rng(7).integers(0, 10, size=5)
second = np.random.default_rng(7).integers(0, 10, size=5)
print("Same seed and same draw:", np.array_equal(first, second))