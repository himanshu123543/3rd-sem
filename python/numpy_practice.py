import numpy as np

# =========================================================
# 1. One-Dimensional Array
# =========================================================

arr = np.array([1, 2, 3, 4, 5])

print("arr:")
print(arr)
print("Type:", type(arr))
print("Shape:", arr.shape)


# =========================================================
# 2. Array with Different Data Types
# =========================================================

arr2 = np.array([1, 2, 3, 4, 5, "prime"])

print("\narr2:")
print(arr2)
print("Type:", type(arr2))
print("Shape:", arr2.shape)


# =========================================================
# 3. Two-Dimensional Array
# =========================================================

arr2D = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("\narr2D:")
print(arr2D)
print("Shape:", arr2D.shape)


# =========================================================
# 4. Zeros Array
# =========================================================

arr1 = np.zeros((2, 3), dtype="int64")

print("\narr1 - Zeros:")
print(arr1)
print("Shape:", arr1.shape)


# =========================================================
# 5. Ones Array
# =========================================================

arr2 = np.ones((5,))

print("\narr2 - Ones:")
print(arr2)
print("Shape:", arr2.shape)


# =========================================================
# 6. Full Array
# =========================================================

arr3 = np.full((3, 4), 100)

print("\narr3 - Full:")
print(arr3)
print("Shape:", arr3.shape)


# =========================================================
# 7. Identity Matrix
# =========================================================

arr4 = np.eye(3)

print("\narr4 - Identity Matrix:")
print(arr4)
print("Shape:", arr4.shape)


# =========================================================
# 8. Arange
# =========================================================

arr5 = np.arange(0, 11, 2)

print("\narr5 - Arange:")
print(arr5)
print("Shape:", arr5.shape)


# =========================================================
# 9. Linspace
# =========================================================

arr6 = np.linspace(1, 100, 4)

print("\narr6 - Linspace:")
print(arr6)
print("Shape:", arr6.shape)


# =========================================================
# 10. Array Properties
# =========================================================

arr7 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("\narr7:")
print(arr7)

# Shape
print("Shape:", arr7.shape)

# Total number of elements
print("Size:", arr7.size)

# Data type
print("Data Type:", arr7.dtype)

# Number of dimensions
print("Dimensions:", arr7.ndim)


# =========================================================
# 11. Convert Integer Array into Float Array
# =========================================================

float_arr7 = arr7.astype(np.float64)

print("\nfloat_arr7:")
print(float_arr7)
print("Data Type:", float_arr7.dtype)


# =========================================================
# 12. RESHAPING
# =========================================================

arr8 = np.array([1, 2, 3, 4, 5, 6])

print("\nOriginal arr8:")
print(arr8)
print("Original Shape:", arr8.shape)

reshaped_arr8 = arr8.reshape(2, 3)

print("\nReshaped arr8:")
print(reshaped_arr8)
print("New Shape:", reshaped_arr8.shape)


# =========================================================
# 13. 1D INDEXING
# =========================================================

arr9 = np.array([10, 20, 30, 40, 50])

print("\n1D Indexing:")
print("First element:", arr9[0])
print("Third element:", arr9[2])
print("Last element:", arr9[-1])
print("Second last element:", arr9[-2])


# =========================================================
# 14. 2D INDEXING
# =========================================================

arr10 = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\n2D Indexing:")
print("Element at [0,0]:", arr10[0, 0])
print("Element at [1,2]:", arr10[1, 2])
print("Element at [2,1]:", arr10[2, 1])


# Complete row
print("First row:", arr10[0])

# Complete column
print("Second column:", arr10[:, 1])


# =========================================================
# 15. 1D SLICING
# =========================================================

arr11 = np.array([10, 20, 30, 40, 50, 60])

print("\n1D Slicing:")

# Start:Stop
print("arr11[1:4]:", arr11[1:4])

# First 3 elements
print("First 3 elements:", arr11[:3])

# From index 3 to end
print("From index 3:", arr11[3:])

# Every second element
print("Every 2nd element:", arr11[::2])

# Reverse array
print("Reverse:", arr11[::-1])


# =========================================================
# 16. 2D SLICING
# =========================================================

arr12 = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])

print("\n2D Slicing:")

# First two rows
print("First two rows:")
print(arr12[:2, :])

# Last two columns
print("Last two columns:")
print(arr12[:, 2:])

# Specific part
print("Selected part:")
print(arr12[0:2, 1:3])


# =========================================================
# 17. FANCY INDEXING - 1D
# =========================================================

arr13 = np.array([10, 20, 30, 40, 50])

print("\nFancy Indexing - 1D:")

result = arr13[[0, 2, 4]]

print("Selected elements:", result)


# =========================================================
# 18. FANCY INDEXING - 2D
# =========================================================

arr14 = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\nFancy Indexing - 2D:")

result2 = arr14[[0, 2], [1, 2]]

print("Selected elements:", result2)


# =========================================================
# 19. BOOLEAN INDEXING
# =========================================================

arr15 = np.array([10, 20, 30, 40, 50, 60])

print("\nBoolean Indexing:")

# Greater than 30
result3 = arr15[arr15 > 30]

print("Elements greater than 30:", result3)


# =========================================================
# 20. BOOLEAN INDEXING - EVEN NUMBERS
# =========================================================

even_numbers = arr15[arr15 % 2 == 0]

print("\nEven Numbers:")
print(even_numbers)


# =========================================================
# 21. BOOLEAN INDEXING - MULTIPLE CONDITIONS
# =========================================================

result4 = arr15[(arr15 > 20) & (arr15 < 60)]

print("\nNumbers greater than 20 and less than 60:")
print(result4)


# =========================================================
# 22. BOOLEAN INDEXING - 2D ARRAY
# =========================================================

arr16 = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

result5 = arr16[arr16 > 50]

print("\n2D Boolean Indexing:")
print("Elements greater than 50:")
print(result5)