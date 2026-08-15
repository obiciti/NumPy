import numpy as np

array = np.arange(1, 21).reshape(4, 5)

print(array)

#Second row
print(array[1])

#Third column
print(array[:, 2])

#First two rows
print(array[0:2])

#Last three columns
print(array[:, -3:])

#Top-right 2x2
print(array[0:2, -2:])

#All values that is greater than 10
print(array[array > 10])