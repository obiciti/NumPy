import numpy as np

data = np.array([12, 15, -1, 18, 0, 21, -5, 17, 1000])

data = data[data > 0]

data_q1 = np.percentile(data, 25)
data_q3 = np.percentile(data, 75)

iqr = data_q3 - data_q1

data = data[(data < data_q3 + 1.5 * iqr) & (data > data_q1 - 1.5 * iqr)]

print(data)