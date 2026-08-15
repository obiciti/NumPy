import numpy as np

temperature = np.array([
    23.5, 24.1, 25.3, 26.0,
    100.0, 24.8, 23.9, -20.0,
    25.1, 26.2
])

temperature = temperature[(temperature >= 15) & (temperature <= 40)]

avg = np.mean(temperature)
print(f"Average temperature: {avg}")

print(f"Highest temperature is {np.max(temperature)} on day {np.argmax(temperature)+1}")

print(f"Temperature measurements higher than the average: {temperature[temperature > avg]}")