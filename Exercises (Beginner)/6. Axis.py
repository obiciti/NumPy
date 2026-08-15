import numpy as np

array = np.array([
    [10, 20, 30],
    [20, 30, 40],
    [30, 40, 50],
    [40, 50, 60]
])

#Find:

#Mean
print(np.mean(array))

#Mean of each column
print(np.mean(array, axis=0))

#Mean of each row
print(np.mean(array, axis=1))

#Max of each column
print(np.max(array, axis=0))

#Min of each row
print(np.min(array, axis=1))

#Axis at its core is the direction used to count the index of the rows/columns/layers/...
#So I imagined the concept like this: To actually count the "number" of rows (for example), you have to move your eyes vertically. At the same time, the values in a columnn are also arranged in vertical form.
#Hence, we can borrow the axis to collapse the rows/... or to find the represent values.
