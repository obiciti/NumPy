import numpy as np

#Simulate rolling a dice 10 000 times
size = 1000000
rng = np.random.default_rng()
dice = rng.integers(1, 7, size=size)

#Count the frequency of each face
#and the emperical probability of each face

one = np.count_nonzero(dice == 1)
print(f"Roll a 1: {one}; Probability: {one/size}")

two = np.count_nonzero(dice == 2)
print(f"Roll a 2: {two}; Probability: {two/size}")

three = np.count_nonzero(dice == 3)
print(f"Roll a 3: {three}; Probability: {three/size}")

four = np.count_nonzero(dice == 4)
print(f"Roll a 4: {four}; Probability: {four/size}")

five = np.count_nonzero(dice == 5)
print(f"Roll a 5: {five}; Probability: {five/size}")

six = np.count_nonzero(dice == 6)
print(f"Roll a 6: {six}; Probability: {six/size}")

values, counts = np.unique(dice, return_counts=True) #Return a tuple with a list of single values and a list of its following counts
print(f"Most appeared face is {values[counts.argmax()]} with {max(counts)} counts.")