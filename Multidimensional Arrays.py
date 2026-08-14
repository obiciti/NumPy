import numpy as np

array =  np.array('A') #Zero-dimensional array

print(array.ndim)

array = np.array([1, 2, 3]) #One-dimensional array (One row)

print(array.ndim)

array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) #Two-dimensional array (Pay attention to the number of brackets)

print(array.ndim)

array = np.array([[[1, 2, 3], [4, 5, 6], [7, 8, 9]],  #Three-dimensional array #First layer
                  [[1, 2, 3], [4, 5, 6], [7, 8, 9]], #Second
                  [[1, 2, 3], [4, 5, 6], [7, 8, 9]]])  #Third

#[1, 2, 3] is called a row, 2 or 3 (elements) counted as columns

print(array.ndim)

#The arrays should have the same number of elements in each list
#We can go beyond 3D (4, 5, 6, ...)

print(array.shape) #-> give you the depth (layers), the number of rows and the number of columns

#Acessing items
#Chain indexing
print(array[0][0][0]) #Layers - Columns - Rows

#(NumPy) Multidimensional indexing (faster)
print(array[0, 1, 1])

six_seven = str(array[0, 1, 2]) + str(array[1, 2, 0])
print(six_seven)