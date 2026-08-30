# Day 3 - NumPy
# Arrays, indexing and mathematical operations

import numpy as np

# 1. Create NumPy arrays
arr = np.array([10, 20, 30, 40, 50])
print("Array:", arr)
print("Array type:", type(arr))
print("Data type:", arr.dtype)
print("Shape:", arr.shape)

# 2. Indexing
print("\nIndexing:")
print("First element:", arr[0])
print("Third element:", arr[2])
print("Last element:", arr[-1])

# 3. Slicing
print("First three elements:", arr[:3])
print("Elements from index 2:", arr[2:])

# 4. Mathematical operations
print("\nMathematical operations:")
print("arr + 10:", arr + 10)
print("arr * 2:", arr * 2)
print("arr / 10:", arr / 10)
print("Square:", arr ** 2)

# 5. Array-to-array operations
arr2 = np.array([1, 2, 3, 4, 5])
print("\nSecond array:", arr2)
print("Addition:", arr + arr2)
print("Multiplication:", arr * arr2)

# 6. Statistics
print("\nStatistics:")
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Minimum:", np.min(arr))
print("Maximum:", np.max(arr))
print("Standard deviation:", np.std(arr))

# 7. 2D array
scores = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [95, 88, 92]
])

print("\n2D student score array:")
print(scores)

print("First student:", scores[0])
print("Math score of first student:", scores[0, 0])
print("Second column:", scores[:, 1])
print("Average of each subject:", np.mean(scores, axis=0))
print("Average of each student:", np.mean(scores, axis=1))
