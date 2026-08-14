import numpy as np

array = np.array([10, 20, 30, 40, 50])

#Create a new array, satisfying:
# 1. Minimum element -> 0
# 2. Maximum element -> 1

x_max = np.max(array) 
x_min = np.min(array)

normalize = (array - x_min)/(x_max - x_min)

print(normalize)