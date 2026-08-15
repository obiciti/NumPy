import numpy as np

area = 1000000
rng = np.random.default_rng()
points = rng.uniform(-1, 1, size=(area, 2))
print(f"Points: {points}")

squared_distance = np.sum(points**2, axis=1)
inside_circle = squared_distance <= 1

points = points[inside_circle]
print(f"Estimation of pi: {4*(len(points)/area)}")