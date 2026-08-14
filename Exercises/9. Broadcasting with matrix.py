import numpy as np

X = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

offset = np.array([1, 10, 100])

print(X / offset)