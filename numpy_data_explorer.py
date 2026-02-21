"""
=============================================================
  PROJECT 1 : NumPy Data Explorer
  Data Science Week 1
=============================================================
  This script walks through the most important NumPy concepts
  step by step, with simple examples and explanations.
=============================================================
"""

import numpy as np
import time
import os

# ── helper to print section headers neatly ──────────────────
def section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

# ─────────────────────────────────────────────────────────────
# 1.  CREATING ARRAYS
# ─────────────────────────────────────────────────────────────
section("1. Creating Arrays")

# From a regular Python list
a = np.array([10, 20, 30, 40, 50])
print("From a list        :", a)

# All zeros (useful for placeholders)
zeros = np.zeros(5)
print("All zeros           :", zeros)

# All ones
ones = np.ones(4)
print("All ones            :", ones)

# A specific value repeated
fives = np.full(4, 5)
print("All fives           :", fives)

# A range of numbers (like Python's range but returns an array)
rng = np.arange(0, 10, 2)          # start=0, stop=10, step=2
print("Range (0 to 10, +2) :", rng)

# Evenly spaced numbers between two values
lin = np.linspace(0, 1, 5)         # 5 values between 0 and 1
print("Linspace (0→1, 5pts):", lin)

# Identity matrix (1s on the diagonal)
eye = np.eye(3)
print("Identity 3×3:\n", eye)

# Random numbers
rand_arr = np.random.randint(1, 100, size=5)
print("Random integers     :", rand_arr)

# 2-D array (matrix)
matrix = np.array([[1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]])
print("2-D Matrix:\n", matrix)


# ─────────────────────────────────────────────────────────────
# 2.  INDEXING & SLICING
# ─────────────────────────────────────────────────────────────
section("2. Indexing & Slicing")

print("Original array      :", a)
print("First element  a[0] :", a[0])
print("Last element  a[-1] :", a[-1])
print("Slice a[1:4]        :", a[1:4])        # elements at index 1,2,3

print("\n2-D Matrix:\n", matrix)
print("Row 0               :", matrix[0])
print("Element [1,2]       :", matrix[1, 2])   # row 1, col 2 → 6
print("Column 1            :", matrix[:, 1])   # all rows, col 1

# Boolean indexing — pick elements that satisfy a condition
print("\nElements > 25       :", a[a > 25])

# Fancy indexing — pick elements at specific positions
print("Fancy a[[0,2,4]]    :", a[[0, 2, 4]])


# ─────────────────────────────────────────────────────────────
# 3.  MATH OPERATIONS
# ─────────────────────────────────────────────────────────────
section("3. Math Operations")

x = np.array([1, 2, 3, 4])
y = np.array([10, 20, 30, 40])

print("x               :", x)
print("y               :", y)
print("x + y           :", x + y)
print("x * y           :", x * y)       # element-wise multiplication
print("x ** 2          :", x ** 2)       # squaring each element
print("sqrt(y)         :", np.sqrt(y))

# Dot product (sum of element-wise products)
print("Dot product x·y :", np.dot(x, y))

# Matrix multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print("\nMatrix A:\n", A)
print("Matrix B:\n", B)
print("A @ B (matrix multiply):\n", A @ B)


# ─────────────────────────────────────────────────────────────
# 4.  STATISTICS (along different axes)
# ─────────────────────────────────────────────────────────────
section("4. Statistical Operations")

data = np.array([[10, 20, 30],
                  [40, 50, 60],
                  [70, 80, 90]])

print("Data:\n", data)
print("Overall mean        :", np.mean(data))
print("Mean of each column :", np.mean(data, axis=0))   # collapse rows
print("Mean of each row    :", np.mean(data, axis=1))   # collapse cols

print("Std deviation       :", np.std(data))
print("Min                 :", np.min(data))
print("Max                 :", np.max(data))
print("Sum of all          :", np.sum(data))
print("Median              :", np.median(data))
print("Cumulative sum row-0:", np.cumsum(data[0]))


# ─────────────────────────────────────────────────────────────
# 5.  RESHAPING & BROADCASTING
# ─────────────────────────────────────────────────────────────
section("5. Reshaping & Broadcasting")

flat = np.arange(1, 13)           # [1, 2, ..., 12]
print("Flat array  :", flat)

reshaped = flat.reshape(3, 4)     # 3 rows × 4 columns
print("Reshaped 3×4:\n", reshaped)

print("Flattened   :", reshaped.flatten())
print("Transposed 4×3:\n", reshaped.T)

# Broadcasting: NumPy automatically "stretches" smaller arrays
# to match larger ones during arithmetic.
row = np.array([1, 2, 3, 4])
print("\nOriginal 3×4 matrix:\n", reshaped)
print("Row to add          :", row)
print("Matrix + Row (broadcast):\n", reshaped + row)


# ─────────────────────────────────────────────────────────────
# 6.  SAVING & LOADING ARRAYS
# ─────────────────────────────────────────────────────────────
section("6. Save & Load")

save_dir = os.path.dirname(os.path.abspath(__file__))

# Save as binary .npy (fast, preserves exact data types)
npy_path = os.path.join(save_dir, "sample_array.npy")
np.save(npy_path, reshaped)
loaded_npy = np.load(npy_path)
print("Saved & loaded .npy :", loaded_npy.shape, "✓")

# Save as human-readable .txt
txt_path = os.path.join(save_dir, "sample_array.txt")
np.savetxt(txt_path, reshaped, fmt="%d")
loaded_txt = np.loadtxt(txt_path)
print("Saved & loaded .txt :", loaded_txt.shape, "✓")


# ─────────────────────────────────────────────────────────────
# 7.  PERFORMANCE: NumPy vs Plain Python
# ─────────────────────────────────────────────────────────────
section("7. Performance Benchmark")

size = 1_000_000
py_list = list(range(size))
np_arr  = np.arange(size)

# Time a plain Python loop (squaring each number)
start = time.time()
result_py = [x**2 for x in py_list]
time_py = time.time() - start

# Time NumPy doing the same thing
start = time.time()
result_np = np_arr ** 2
time_np = time.time() - start

print(f"Python list : {time_py:.4f} seconds")
print(f"NumPy array : {time_np:.4f} seconds")
print(f"NumPy is ~{time_py / time_np:.0f}× faster!")

print("\n✅ Project 1 complete!\n")
