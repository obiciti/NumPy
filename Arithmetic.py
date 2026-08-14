import numpy as np


array = np.array([1.01, 2.51, 3.99])


#Scalar arithmetic
print(array + 1) #Each value will increase by 1
print(array - 2)
print(array * 3)
print(array / 4)
print(array ** 5)

#Vectorized math functions
print(np.sqrt(array))
print(np.round(array))
print(np.floor(array))
print(np.ceil(array))

print(np.pi) #Return pi

radius = np.array([1, 2, 3])

print(np.pi * radius**2)

#Element-wise arithmetic
array1 = np.array([1, 2, 3])
array2 = np.array([4, 5, 6])

print(array1 + array2)
print(array1 - array2)
print(array1 * array2)
print(array1 / array2)
print(array2 ** array1)

#Comparison operators

scores = np.array([91, 55, 100, 73, 82, 64])

print(scores == 100) #Return list of bools
print(scores < 60)

scores[scores < 60] = 0 #Assigning value to elements satisfying the subscript operator
print(scores)