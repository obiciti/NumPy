import numpy as np

rng = np.random.default_rng(seed=1) #Random and reproduce the same results

print(rng.integers(1, 7))
print(rng.integers(low=1, high=101, size=3))
print(rng.integers(low=1, high=101, size=(4, 4)))

np.random.seed(seed=1) #You will reproduce the same results all over again

print(np.random.uniform()) #Uniform distribution: each elements have the same possibility of being selected
print(np.random.uniform(low = -1, high = 1, size = 4))
print(np.random.uniform(low = -1, high = 1, size = (4, 4, 4)))

#Shuffle
rng = np.random.default_rng()

array = np.array([0, 1])
rng.shuffle(array)

print(array)

number = rng.choice(array)
print(number)

number = rng.choice(array, size=(4, 4, 4))
print(number)