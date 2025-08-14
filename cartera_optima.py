#Tarea del 23 de marzo
import yfinance as yf
import numpy as np
from scipy.optimize import minimize
import matplotlib.pyplot as plt
from tabulate import tabulate
from datetime import date
 
# List of stock symbols
stocks = ['TSLA', 'MSFT', 'V', 'WBA']
 
end = date.today()
print("Today's date:", end)
# Download historical stock prices
stock_data = yf.download(stocks, start='2023-01-01', end=end)
 
# Extract adjusted closing prices
closing_prices = stock_data['Close']
 
# Calculate daily returns
daily_returns = closing_prices.pct_change().dropna()
 
# Objective function - Sharpe ratio
def objective(weights):
    portfolio_return = np.sum(daily_returns.mean() * weights) * 252   # 252 trading days in a year
    portfolio_volatility = np.sqrt(np.dot(weights.T, np.dot(daily_returns.cov() * 252, weights)))
    sharpe_ratio = (portfolio_return - 0.02) / portfolio_volatility   # Using annual risk-free rate
    return -sharpe_ratio   # Minimize the negative Sharpe ratio to maximize Sharpe ratio
 
# Constraints - weights sum to 1
constraints = ({'type': 'eq', 'fun': lambda weights: np.sum(weights) - 1})
 
# Bounds - weights between 0 and 1
bounds = tuple((0, 1) for _ in range(len(stocks)))
 
# Initial guess - equal weights
initial_weights = [1. / len(stocks) for _ in stocks]
 
# Optimize
result = minimize(objective, initial_weights, method='SLSQP', bounds=bounds, constraints=constraints)
 
# Extracting optimized weights
optimal_weights = np.round(result.x, 4)
 
# Calculate optimal portfolio statistics
optimal_portfolio_return = np.sum(daily_returns.mean() * optimal_weights) * 252
optimal_portfolio_volatility = np.sqrt(np.dot(optimal_weights.T, np.dot(daily_returns.cov() * 252, optimal_weights)))
 
# Efficient Frontier
num_portfolios = 10000
results = np.zeros((3, num_portfolios))
risk_free_rate = 0.02
 
for i in range(num_portfolios):
    weights = np.random.random(len(stocks))
    weights /= np.sum(weights)
 
    portfolio_return = np.sum(daily_returns.mean() * weights) * 252
    portfolio_volatility = np.sqrt(np.dot(weights.T, np.dot(daily_returns.cov() * 252, weights)))
 
    results[0,i] = portfolio_return
    results[1,i] = portfolio_volatility
    results[2,i] = (portfolio_return - risk_free_rate) / portfolio_volatility
 
# Extracting efficient frontier data
returns = results[0]
volatility = results[1]
sharpe_ratios = results[2]
 
# Calculate the Capital Market Line (CML)
cml_x = np.linspace(0, 0.3, 100)   # Adjust the range of x values as needed
cml_y = risk_free_rate + (optimal_portfolio_return - risk_free_rate) / optimal_portfolio_volatility * cml_x
 
# Plot the efficient frontier
plt.figure(figsize=(10, 6))
plt.scatter(volatility, returns, c=sharpe_ratios, cmap='viridis')
plt.colorbar(label='Sharpe Ratio')
plt.title('Efficient Frontier with Capital Market Line')
plt.xlabel('Volatility')
plt.ylabel('Return')
 
# Plot the Capital Market Line
plt.plot(cml_x, cml_y, color='red', linestyle='--', label='Capital Market Line')
 
# Highlight the optimal portfolio
plt.scatter(optimal_portfolio_volatility, optimal_portfolio_return, marker='*', color='red', s=200, label='Optimal Portfolio')
 
# Display the legend
plt.legend()
 
plt.show()
 
# Display the portfolio weights and statistics
print("\nOptimal Portfolio Weights (Rounded to 4 Decimals):")
print(tabulate(zip(stocks, optimal_weights), headers=['Symbol', 'Weight'], tablefmt='pretty'))
 
print("\nOptimal Portfolio Statistics:")
print("Expected Return:", round((optimal_portfolio_return),2))
print("Volatility:", round((optimal_portfolio_volatility),2))
print("Sharpe Ratio:",round(( (optimal_portfolio_return - risk_free_rate) / optimal_portfolio_volatility),2))