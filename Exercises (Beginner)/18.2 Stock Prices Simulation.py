import numpy as np

rng = np.random.default_rng()

simulations = 10000
days = 252
initial_price = 100

returns = rng.normal(size=(simulations, days), loc=0.0005, scale=0.02)

r = 1 + returns
r = np.insert(r, 0, initial_price, axis=1)

prices = np.cumprod(r, axis=1)
final_price = prices[:, -1]

mean_final_price = np.mean(final_price)
print(f"Average of 10 000 possible final prices: {mean_final_price}")

median_final_price = np.median(final_price)
print(f"Median: {median_final_price}")

std_final_price = np.std(final_price)
print(f"Standard deviation: {std_final_price}")

min_final_price = np.min(final_price)
print(f"Minimum final price: {min_final_price}")

max_final_price = np.max(final_price)
print(f"Maximum final price: {max_final_price}")

p5_final_price = np.percentile(final_price, 5)
print(f"Percentile 5%: {p5_final_price}")

p95_final_price = np.percentile(final_price, 95)
print(f"Percentile 95%: {p95_final_price}")

n_120 = len(final_price[final_price>=120])
print(f"Chances that final prices is greater than or equal 120: {n_120/simulations}")

n__120 = len(final_price[final_price>120])
print(f"Chances that final prices is greater than 120: {n__120/simulations}")

n_110 = len(final_price[final_price>110])
print(f"Chances that final prices is greater than 110: {n_110/simulations}")

n_150 = len(final_price[final_price>150])
print(f"Chances that final prices is greater than 150: {n_150/simulations}")

n_80 = len(final_price[final_price<80])
print(f"Chances that final prices is less than 80: {n_80/simulations}")
