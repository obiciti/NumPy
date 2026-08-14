import numpy as np

#Filtering = Refers to the process of selecting elements from
#an array that match a given condition

ages = np.array([[21, 17, 19, 20, 16, 30, 18, 65],
                 [39, 22, 15, 99, 18, 19, 20, 21]])

teenagers = ages[ages < 18]
adults = ages[(ages >= 18) & (ages <= 65)] #Since NumPy uses C-style array, we use '&' for 'and'
# or adults = ages[(ages >= 18) | (ages <= 65)]
evens = ages[ages % 2 == 0]

print(ages)
print(teenagers)
print(adults)
print(evens)

adults = np.where(ages >= 18, ages, 0) #Condition - Array - Fillers (for retain the original shape)
print(adults)