import numpy as np

#Use NumPy to generate 1000 random integers in range [0, 100)
rng = np.random.default_rng()
array = rng.integers(low=0, high=100, size=1000)

#Find:
print(f"Mean: {np.mean(array)}")

print(f"Median: {np.median(array)}")

print(f"Standard deviation: {np.std(array)}")

print(f"Min: {np.min(array)}")

print(f"Max: {np.max(array)}")

print(f"Numbers of elements greater than 50: {len(array[array > 50])}")

print(f"Percentage of elements greater than 50: {(len(array[array > 50]))/1000*100}%")