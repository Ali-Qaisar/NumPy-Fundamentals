"Broadcast a bonus across rows and summarize the original scores."
import numpy as np

# Rows are students; columns are subjects.
scores = np.array([[70, 80, 90], [60, 75, 85], [95, 85, 95]])
bonus = np.array([5, 0, 2])

print("With subject bonuses:\n", scores + bonus, sep="")
print("With a flat bonus:\n", scores + 2, sep="")
print("Original total:", np.sum(scores))
print("Original mean:", f"{np.mean(scores):.2f}")
print("Minimum:", np.min(scores))
print("Maximum:", np.max(scores))
print("Population standard deviation:", f"{np.std(scores):.2f}")
print("Mean by subject (axis=0):", np.round(np.mean(scores, axis=0), 2))
print("Total by student (axis=1):", np.sum(scores, axis=1))