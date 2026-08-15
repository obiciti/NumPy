import numpy as np

#Create new array by subtracting mean of "array" from each elements
#Then, check the mean of the new array

array = np.array([10, 15, 20, 25, 30])

arr_mean = np.mean(array)

new_array = array - arr_mean

new_arr_mean = np.mean(new_array)

print(new_array)
print(new_arr_mean)
