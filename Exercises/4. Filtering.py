import numpy as np

array = np.array([12, 5, 18, 7, 23, 9, 31, 14, 2, 27])

#New array with elements' value > 15
array01 = array[array > 15]
print(array01)

#Numbers from 10 -> 25
array02 = array[(10 <= array) & (array <= 25)]
print(array02)

#Odd numbers
array03 = array[array % 2 != 0]
print(array03)

#Even numbers greater than 10
array04 = array[(array % 2 == 0) & (array > 10)]
print(array04)