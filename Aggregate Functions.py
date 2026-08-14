import numpy as np

#Aggregate functions = summarize data and typically return a single value

array = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])

print(np.sum(array))
print(np.mean(array))
print(np.std(array)) #Standard deviation
print(np.var(array)) #Variance
print(np.min(array))
print(np.max(array))
print(np.argmin(array)) #What is the position of the minimum value?
print(np.argmax(array))

print(np.sum(array, axis=0)) #If axis=0, we are applying this to all the columns
print(np.sum(array, axis=1)) #If axis=1, we are summing all the rows within the array

array = np.array([[[1, 2, 3, 4], [5, 6, 7, 8]],
                  [[1, 2, 3, 4], [5, 6, 7, 8]]])

print(np.sum(array, axis=2)) 
#If axis=2, in 3D arrays, they will sum up all the rows within the layers