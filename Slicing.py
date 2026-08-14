import numpy as np

array = np.array([[1, 2, 3, 4], 
                  [5, 6, 7, 8], 
                  [9, 10, 11, 12], 
                  [13, 14, 15, 16]])

#Row selection
#array[start:end:step]
print(array[0:4:2]) #-> give row 0 and 2
print(array[::-1])

#Column selection:
print(array[:, 0]) #Selecting all rows and the first column
print(array[:, 0:3]) #Print all rows, first three columns
print(array[:, ::2]) #Print every second rows
print(array[0:2, 0:2])