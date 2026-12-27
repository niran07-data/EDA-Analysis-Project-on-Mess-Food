#   NUMPY = numerical python

# Actually NUMPY was written in C and FORTRAN, but it provides a powerful interface for numerical computations in Python.

# performs vectorized operations on arrays and matrices.
""" such as in numpy ===  np.array([1,2,3]) * 2 = [2,4,6]
but in python ===  [1,2,3] * 2 = [1,2,3,1,2,3] """


"""
IN THIS TUTORIAL:
1. multidimensional arrays
2. array shape
3. multidimensional array indexing
4. slicing using numpy 
5. arithmetic operations
6. broadcasting in numpy
7. aggregate functions in numpy
8. filtering arrays in numpy
9. reshaping arrays in numpy
10. random number generation in numpy



import numpy as np
print(np.__version__)

array = np.array([1, 2, 3])
array2 = array*2
print(array2)  # Output: [2 4 6]

# multidimensional arrays
array = np.array('A')
print(array.ndim)  # Output: 0 (scalar)

array = np.array(['A', 'B', 'C'],
                 ['D', 'E', 'F'],
                 ['G', 'H', 'I'])
print(array.ndim)  # Output: 2 (2D array)

array = np.array([[[1, 2, 3], [4, 5, 6]],
                 [[7, 8, 9], [10, 11]]])
print(array.ndim)  # Output: 3 (3D array)

# array shape
array = np.array([[1, 2, 3],
                  [4, 5, 6]])
print(array.shape)  # Output: (2, 3) (2 rows, 3 columns)

array = np.array([[[1, 2, 3], [4, 5, 6]],
                 [[7, 8, 9], [10, 11, 12]]])
print(array.shape)  # Output: (2, 2, 3) (2 blocks, 2 rows, 3 columns)

# Multidimensional array indexing
array = np.array([[[1, 2, 3], [4, 5, 6]],
                 [[7, 8, 9], [10, 11, 12]]])
print(array[0, 1, 2])  # Output: 6 (first block, second row, third column)
print(array[1, 0, 1])  # Output: 8 (second block, first row, second column)
# Output: [10 11 12] (second block, second row, all columns)
print(array[1, 1, :])
print(array[:, 0, 0])  # Output: [1 7] (all blocks, first row, first column)
print(array[0, :, 1])  # Output: [2 5] (first block, all rows, second column)


number = array[0, 1, 2] + array[1, 0, 1]
print(number)  # Output: 14 (6 + 8)

# Slicing using numpy:

array = np.array([[1, 2, 3, 4],
                  [5, 6, 7, 8],
                  [9, 10, 11, 12],
                  [13, 14, 15, 16]])
print(array[0])      # Output: [1 2 3 4] (first row)
print(array[1])      # Output: [5 6 7 8] (second row)
print(array[-1])    # Output: [13 14 15 16] (last row)

# row slicing
# Output: [[ 1  2  3  4] [ 5  6  7  8] [ 9 10 11 12]] (first three rows)
print(array[0:3])
print(array[0:4:2])  # Output: [[ 1  2  3  4] [ 9 10 11 12]] (every second row)
print(array[::2])   # Output: [[ 1  2  3  4] [ 9 10 11 12]] (every second row)
# Output: [[13 14 15 16] [ 9 10 11 12] [ 5  6  7  8] [ 1  2  3  4]] (rows in reverse order)
print(array[::-1])

# column slicing
print(array[:, 0])   # Output: [ 1  5  9 13] (first column)
print(array[:, 1])   # Output: [ 2  6 10 14] (second column)
print(array[:, -1])  # Output: [ 4  8 12 16] (last column)
# Output: [[ 1  2] [ 5  6] [ 9 10] [13 14]] (first two columns)
print(array[:, 0:2])
# Output: [[ 1  3] [ 5  7] [ 9 11] [13 15]] (every second column)
print(array[:, ::2])
# Output: [[16 15 14 13] [12 11 10  9] [ 8  7  6  5] [ 4  3  2  1]] (columns in reverse order)
print(array[:, ::-1])

# slicing both rows and columns
# Output: [[1 2] [5 6]] (first two rows and first two columns)
print(array[0:2, 0:2])
# Output: [[3 4] [7 8]] (first two rows and last two columns)
print(array[0:2, 2:])
# Output: [[ 9 10] [13 14]] (last two rows and first two columns)
print(array[2:, 0:2])
# Output: [[11 12] [15 16]] (last two rows and last two columns)
print(array[2:, 2:])


# Arithmetic operations

# Sclar arithmetic operations on numpy arrays

array1 = np.array([[1, 2, 3]])
print(array1 + 2)  # Output: [[3 4 5]] (adds 2 to each element)
print(array1 - 1)  # Output: [[0 1 2]] (subtracts 1 from each element)
print(array1 * 3)  # Output: [[3 6 9]] (multiplies each element by 3)
print(array1 / 2)  # Output: [[0.5 1. 1.5]] (divides each element by 2)
print(array1 ** 2)  # Output: [[1 4 9]] (squares each element)
print(array1 % 2)  # Output: [[1 0 1]] (modulus 2 of each element)

# Vectorized arithmetic operations on numpy arrays

array2 = np.array([[4.3, 5.5, 6.7]])
# Output: [[2.07364414 2.34520788 2.58843539]] (square root of each element)
print(np.sqrt(array2))
# Output: [[1.45861503 1.70474809 1.90210753]] (natural logarithm of each element)
print(np.log(array2))
# Output: [[73.6997874  244.69193226 808.04241419]] (exponential of each element)
print(np.exp(array2))
# Output: [[4. 6. 7.]] (rounds each element to nearest integer)
print(np.round(array2))
print(np.ceil(array2))    # Output: [[5. 6. 7.]] (ceiling of each element)
print(np.floor(array2))   # Output: [[4. 5. 6.]] (floor of each element)
print(np.pi)      # Output: 3.141592653589793 (value of pi)

# scalar and vectorized operation combined

radii = np.array([1, 2, 3])
# Output: [ 3.14159265 12.56637061 28.27433388] (area of circles with given radii)
print(np.pi * radii**2)

# element wise arithmetic operations between two numpy arrays
array1 = np.array([[1, 2, 3]])
array2 = np.array([[4, 5, 6]])

print(array1 + array2)  # Output: [[5 7 9]] (element-wise addition)
print(array1 - array2)  # Output: [[-3 -3 -3]]
print(array1 * array2)  # Output: [[ 4 10 18]] (element-wise multiplication)
print(array1 / array2)  # Output: [[0.25 0.4  0.5 ]] (element-wise division)
# Output: [[  1  32 729]] (element-wise exponentiation)
print(array1 ** array2)
print(array2 % array1)  # Output: [[0 1 0]] (element-wise modulus)

# comparison operations between two numpy arrays
# Output: [[ True  True  True]] (element-wise less than)
print(array1 < array2)
# Output: [[ True  True  True]] (element-wise less than or equal to)
print(array1 <= array2)
# Output: [[False False False]] (element-wise greater than)
print(array1 > array2)
# Output: [[False False False]] (element-wise greater than or equal to)
print(array1 >= array2)
# Output: [[False False False]] (element-wise equality)
print(array1 == array2)
# Output: [[ True  True  True]] (element -wise inequality)
print(array1 != array2)


# Broadcasting in numpy
# Broadcasting allows numpy to perform arithmetic operations on arrays of different shapes.
# The dimensions have the following rule :
# the dimensions have the same size  or  One of the dimensions has size 1.

array1 = np.array([[1, 2, 3, 4]])
array2 = np.array([[1], [2], [3], [4]])
print(array1.shape)  # Output: (1, 4)
print(array2.shape)  # Output: (4, 1)
print(array1*array2)
# Output:  [[ 1  2  3  4]
#          [ 2  4  6  8]
#          [ 3  6  9 12]
#          [ 4  8 12 16]]
# Here, array1 is broadcasted to shape (4, 4) and array2 is broadcasted to shape (4, 4) for the multiplication operation.

array3 = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8]])
array4 = np.array([[10], [20], [30], [40]])
print(array3.shape)  # Output: (2, 4)
print(array4.shape)  # Output: (4, 1)
print(array3 * array4)  # ValueError: shapes (2,4) and (4,1) not aligned
# Here, the shapes (2, 4) and (4, 1) are not compatible for broadcasting, so a ValueError is raised.


array1 = np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]])
array2 = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
print(array1*array2)
# Output: [[ 1  2  3  4  5  6  7  8  9 10]
#          [ 2  4  6  8 10 12 14 16 18 20]
#          [ 3  6  9 12 15 18 21 24 27 30]
#          [ 4  8 12 16 20 24 28 32 36 40]
#          [ 5 10 15 20 25 30 35 40 45 50]
#          [ 6 12 18 24 30 36 42 48 54 60]
#          [ 7 14 21 28 35 42 49 56 63 70]
#          [ 8 16 24 32 40 48 56 64 72 80]
#          [ 9 18 27 36 45 54 63 72 81 90]
#          [10 20 30 40 50 60 70 80 90 100]]
# Here, array1 is broadcasted to shape (10, 10) and array2


# Aggregate functions in numpy
# === summarizing data in numpy arrays and typically return a single value.

array = np.array([[1, 2, 3, 4, 5],
                  [6, 7, 8, 9, 10]])
print(np.sum(array))          # Output: 55 (sum of all elements)
print(np.mean(array))         # Output: 5.5 (mean of all elements)
print(np.median(array))       # Output: 5.5 (median of all elements
# Output: 2.8722813232690143 (standard deviation of all elements)
print(np.std(array))
print(np.var(array))          # Output: 8.25 (variance of all elements)
print(np.min(array))          # Output: 1 (minimum value)
print(np.max(array))          # Output: 10 (maximum value)
print(np.argmin(array))       # Output: 0 (index of minimum value)
print(np.argmax(array))       # Output: 9 (index of maximum value).
print(np.sum(array, axis=0))   # Output: [ 7  9 11 13 15] (sum of each column)
print(np.sum(array, axis=1))   # Output: [15 40] (sum of each row)


# Filtering arrays in numpy
# === selecting elements from a numpy array based on a matching condition.

ages = np.array([[22, 25, 18, 30, 27, 19, 24, 21, 29, 23],
                 [31, 35, 28, 40, 33, 26, 38, 32, 36, 34]])
# Create a boolean mask for ages greater than or equal to 25
teen = ages[ages < 25]
adult = ages[ages >= 25]

print(teen)  # Output: [22 18 19 24 21 23 28 26]
print(adult)  # Output: [25 30 27 31 35 40 33 38 32 36 34]
# Output: [22 18 30 24 26 28 40 38 32 36] (even ages)
print(ages[ages % 2 == 0])
print(ages[ages % 2 != 0])  # Output: [25 27 19 21 29 31 35 33] (odd ages)

adults = np.where(ages >= 30, ages, 0)
print(adults)  # Output: [[ 0  0  0 30  0  0  0  0 29  0]
#          [31 35  0 40 33  0 38 32 36 34]] (ages >= 30, else 0)


# Reshaping arrays in numpy
# === changing the shape of a numpy array without changing its data.
array = np.array([[1, 2, 3, 4, 5, 6],
                  [7, 8, 9, 10, 11, 12]])
reshaped_array = array.reshape(3, 4)
print(reshaped_array)   # Output: [[ 1  2  3  4]
#          [ 5  6  7  8]
#          [ 9 10 11 12]]
flattened_array = array.flatten()
print(flattened_array)  # Output: [ 1  2  3  4  5  6  7  8  9 10 11 12]
transposed_array = array.T
print(transposed_array)  # Output: [[ 1  7]
#          [ 2  8]
#          [ 3  9]
#          [ 4 10]
#          [ 5 11]
#          [ 6 12]]
expanded_array = np.expand_dims(array, axis=0)
print(expanded_array)   # Output: [[[ 1  2  3  4  5  6]
#           [ 7  8  9 10 11 12]]
squeezed_array = np.squeeze(expanded_array)
print(squeezed_array)   # Output: [[ 1  2  3  4  5  6]
#          [ 7  8  9 10 11 12]]
# Note: The expanded_array and squeezed_array will be the same as the original array in this case.
# because the original array is already 2D.


# random number generation in numpy
# === generating random numbers for simulations, sampling, and other applications.

random_array = np.random.rand(3, 4)
print(random_array)  # Output: A 3x4 array of random numbers between 0 and 1

rng = np.random.default_rng()
# Output: A random integer between 1 and 6 (inclusive of 1, exclusive of 7)
print(rng.integers(1, 7))
# Output: A random integer between 1 and 100 (inclusive of 1, exclusive of 101)
print(rng.integers(low=1, high=101))
# Output: A 3x4 array of random integers between 1 and 100 (inclusive of 1, exclusive of 101)
print(rng.integers(low=1, high=101, size=(3, 4)))


print(np.random.uniform())  # Output: A random float between 0.0 and 1.0
# Output: A random float between 10.0 and 20.0
print(np.random.uniform(10, 20))
# Output: A 2x3 array of random floats between 10.0 and 20.0
print(np.random.uniform(10, 20, size=(2, 3)))

rng = np.random.default_rng()
array = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
rng.shuffle(array)
# Output: The array elements in random order, e.g., [3, 1, 7, 10, 2, 5, 8, 4, 6, 9]
print(array)
# Output: A new array with the elements of the original array in random order, e.g., [6, 2, 9, 1, 5, 10, 3, 8, 4, 7]
print(rng.permutation(array))
print(rng.choice(array))  # Output: A random element from the array, e.g., 4
# Output: An array of 5 random elements from the array, e.g., [7, 2, 9, 1, 5]
print(rng.choice(array, size=5,))
# Output: A 2x3 array of random elements from the array, e.g., [[3, 8, 1], [6, 10, 4]]
print(rng.choice(array, size=(2, 3)))
# Output: An array of 5 unique random elements from the array, e.g., [2, 7, 1, 9, 4]
print(rng.choice(array, size=5, replace=False))

# End of NUMPY tutorial

"""
