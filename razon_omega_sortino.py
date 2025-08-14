#29 de Abril del 25

#Omega ratio y Sortinio

import yfinance as yf
import pandas as pd
import numpy as np
from tabulate import tabulate
from datetime import datetime

# Define tickers and download data
# Define tickers and download data
tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN']
end = datetime.now()

# Download historical stock prices
data = yf.download(tickers, start="2022-01-01", end=end)['Close']

print()
print("Today's date:", end)

# Calculate daily returns
returns = data.pct_change().dropna()

# Target return (τ) for LPM
target_return = 0.0

# Prepare results
risk_measures = {'Ticker': [], 'FLPM (Omega Ratio)': [], 'SLPM (Sortino Ratio)': []}

# Calculate FLPM and SLPM
for ticker in tickers:
    ret = returns[ticker]

    # First Lower Partial Moment (Average shortfall)
    flpm = np.mean(np.maximum(0, target_return - ret))

    # Second Lower Partial Moment (Downside deviation)
    slpm = np.sqrt(np.mean(np.maximum(0, target_return - ret) ** 2))

    risk_measures['Ticker'].append(ticker)
    risk_measures['FLPM (Omega Ratio)'].append(flpm)
    risk_measures['SLPM (Sortino Ratio)'].append(slpm)

# Create DataFrame
risk_df = pd.DataFrame(risk_measures)

# Display using tabulate
print(tabulate(risk_df, headers='keys', tablefmt='github', floatfmt=".6f"))



tickers = ['TSLA', 'MSFT', 'A', 'WBA']
end = datetime.now()

# Download historical stock prices
data = yf.download(tickers, start="2022-01-01", end=end)['Close']

print()
print("Today's date:", end)

# Calculate daily returns
returns = data.pct_change().dropna()

# Target return (τ) for LPM
target_return = 0.0

# Prepare results
risk_measures = {'Ticker': [], 'FLPM (Omega Ratio)': [], 'SLPM (Sortino Ratio)': []}

# Calculate FLPM and SLPM
for ticker in tickers:
    ret = returns[ticker]

    # First Lower Partial Moment (Average shortfall)
    flpm = np.mean(np.maximum(0, target_return - ret))

    # Second Lower Partial Moment (Downside deviation)
    slpm = np.sqrt(np.mean(np.maximum(0, target_return - ret) ** 2))

    risk_measures['Ticker'].append(ticker)
    risk_measures['FLPM (Omega Ratio)'].append(flpm)
    risk_measures['SLPM (Sortino Ratio)'].append(slpm)

# Create DataFrame
risk_df = pd.DataFrame(risk_measures)

# Display using tabulate
print(tabulate(risk_df, headers='keys', tablefmt='github', floatfmt=".6f"))
