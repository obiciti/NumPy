import numpy as np

rng = np.random.default_rng()

initial_price = 100
days = 252

returns = rng.normal(size=days, loc=0.0005, scale=0.02)

r = 1 + returns
r = np.insert(r, 0, initial_price)

#Calculate the prices with the formula P = I * (1 + r)
prices = np.cumprod(r)
final_price = prices[-1]

print(f"Price evolution: {prices}")
print(f"Final price: {final_price}")


#Compare daily_returns to returns
daily_returns = (prices[1:]/prices[:-1]) - 1
'''print(returns, daily_returns)'''

#Calculate mean return
mean_return = np.mean(daily_returns)
print(f"Average daily return: {mean_return}")

#Calculate volatility
std_returns = np.std(returns)
volatility =  std_returns * np.sqrt(252)
print(f"Standard deviation (returns): {std_returns}")
print(f"Volatility: {volatility}")

#Max and min
print(f"Maximum daily return: {np.max(daily_returns)}")
print(f"Minimum daily return: {np.min(daily_returns)}")

#Overall return
overall_return = final_price / initial_price - 1
print(f"Overall return: {overall_return}")