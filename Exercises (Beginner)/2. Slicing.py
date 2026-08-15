import numpy as np

# np.arange(start, stop): creates a NumPy array containing evenly spaced values 
#                         within a specified half-open interval [start, stop)

array = np.arange(1, 21)

#First 5 elements
print(array[0:5])

#Last 5 elements
print(array[-5:])

#Even elements
print(array[array % 2 ==0])

#7 -> 15
print(array[6:15])

#Odd index
print(array[0::2])

#Reversed array
print(array[::-1])