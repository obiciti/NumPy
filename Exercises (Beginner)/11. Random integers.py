import numpy as np 

#Create a 10x10 matrix including random integers from 1 to 100

rng = np.random.default_rng()

array = rng.integers(low=1, high=100, size=(10,10))
print(array)

#Max of the whole matrix
print(np.max(array))

#Index of the max value
print(np.argmax(array))

#Min of the whole matrix
print(np.min(array))

#Index of the min value
print(np.argmin(array))

#Number of values greater than 90
print(len(array[array > 90]))

#Index of values greater than 90
col, row = np.where(array > 90)
print(col)
print(row)
