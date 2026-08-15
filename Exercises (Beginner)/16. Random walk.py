import numpy as np

rng = np.random.default_rng()
particle = 0
arr = []

for i in range(10000):
    step = int(rng.choice([-1, 1]))
    particle = particle + step
    arr.append(particle)

arr = np.array(arr)
print(arr)


print(f"Last position: {particle}")
print(f"Furthest position to the right: {np.max(arr)}")
print(f"Furthest position to the left: {np.min(arr)}")
print(f"Particle at positions greater than 0 for {len(arr[arr>0])} times.")
print(f"Furthest distance from 0 particle has achieved: {np.max(np.abs(arr))}")

