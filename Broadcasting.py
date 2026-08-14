import numpy as np

#Broadcasting allows NumPy to perform operations on arrays with different shapes by virtually expanding dimensions
#so they match the larger array's shape

#Conditions:
# - The dimensions have the same size
# OR
# - One of the dimensions has a size of 1

array1 = np.array([[1, 2, 3, 4]])
array2 = np.array([[1], [2], [3], [4]])

print(array1.shape)
print(array2.shape) #One of the dimensions has a size of 1

print(array1 * array2) #The shape is 4 by 4

array1 = np.array([[1, 2, 3, 4], [1, 2, 3, 4]])
array2 = np.array([[1], [2], [3], [4]])

'print(array1 * array2)' #ValueError #These arrays are incompatible


array1 = np.array([[1, 2, 3, 4], 
                   [5, 6, 7, 8],
                   [9, 10, 11, 12], 
                   [13, 14, 15, 16]])

array2 = np.array([[1], [2], [3], [4]])

print(array1.shape)
print(array2.shape)

print(array1 * array2)