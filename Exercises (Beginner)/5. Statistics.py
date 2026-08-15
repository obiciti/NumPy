import numpy as np

scores = np.array([72, 85, 91, 64, 88, 76, 95, 83, 69, 90])

#Find:

#Mean
mean = np.mean(scores)
print(mean)

#Median
print(np.median(scores))

#Min
print(np.min(scores))

#Max
print(np.max(scores))

#Range
print(np.ptp(scores)) #Peak-to-peak

#Standard deviation
print(np.std(scores))

#Scores that are higher than mean
print(scores[scores > mean])