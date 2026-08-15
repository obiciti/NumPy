import numpy as np

rng = np.random.default_rng()

size = 1000000
numbers = rng.normal(1, 101, size=size) #Generate numbers from normal distribution
#At first I used rng.integers to conclude that normal distribution is not applicable in every case

std = np.std(numbers)
mean = np.mean(numbers)

print(f"Mean: {mean}")
print(f"Standard deviation: {std}")
print(f"Max: {np.max(numbers)}")
print(f"Min: {np.min(numbers)}")

first_std = numbers[(numbers >= mean - std) & (numbers <= mean + std)]
print(f"Percentage of numbers in range of mean +- 1 std: {len(first_std)/size*100}%")

second_std = numbers[(numbers >= mean - 2*std) & (numbers <= mean + 2*std)]
print(f"Percentage of numbers in range of mean +- 2 std: {len(second_std)/size*100}%")

third_std = numbers[(numbers >= mean - 3*std) & (numbers <= mean + 3*std)]
print(f"Percentage of numbers in range of mean +- 3 std: {len(third_std)/size*100}%")