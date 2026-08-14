import numpy as np

array = np.array([3, 7, 2, 9, 4, 1, 8, 5, 6])

#Print shape, ndim, dtype
print(array.shape)
print(array.ndim)
print(array.dtype)

#Find the maximum and minimum elements
print(np.max(array))
print(np.min(array))

#Find the mean value
print(np.mean(array))

#Find the sum value
print(np.sum(array))

#Find the median value
print(np.median(array))