import numpy as np

raw = np.random.randint(0, 101, size=(1000, 10))

#Invalid rows: if a row has at least 1 value that is lower than 10 

print(raw)

arr = raw[(raw >= 10).all(axis=1)]
print(arr)

#Calculate each features' mean
mean = np.mean(arr, axis=0)
print(mean)

#Center each feature
centered_arr = arr - mean
print(centered_arr)

#Calculate feature std
std = np.std(centered_arr, axis=0)
print(std)

#Standardize each feature
standardized_arr = centered_arr / std
print(standardized_arr)

#Justify that: mean = 0, std = 1
standardized_mean = np.mean(standardized_arr, axis=0)
print(np.round(standardized_mean, 2))

standardized_std = np.std(standardized_arr, axis=0)
print(standardized_std)