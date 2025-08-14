'''
Explicación:
Valor en riesgo (VaR)
### 🔹 1. Value at Risk (VaR)
 
**Definition:**  
VaR estimates the potential loss in value of a portfolio or asset over a defined period for a given confidence level.
 
**Formula (Historical Method):**  
$
\text{VaR}_{\alpha}(X) = \text{Quantile}_{\alpha}(X)
$
Where:
- $ \alpha $ is the significance level (e.g., 5%).
- $ X $ is the distribution of portfolio returns.
 
**Interpretation:**  
> *"There is a 5% chance the asset will lose more than VaR in a single day."*
 
---
 
### 🔹 2. Conditional Value at Risk (CVaR)
 
**Definition:**  
CVaR is the expected loss given that the loss exceeds the VaR threshold.
 
**Formula:**  
$$
\text{CVaR}_{\alpha}(X) = \mathbb{E}[X \mid X \leq \text{VaR}_{\alpha}(X)]
$$
 
**Interpretation:**  
> *"If losses exceed the 5% VaR, the average loss is CVaR."*
 
---
 
### 🔹 3. Entropic Value at Risk (EVaR)
 
**Definition:**  
EVaR is a coherent and convex risk measure derived from information theory. It provides an upper bound for both VaR and CVaR.
 
**Formula:**  
$$
\text{EVaR}_{\alpha}(X) = \inf_{x \in \mathbb{R}} \left\{ x + \frac{1}{\lambda} \log\left( \frac{1}{\alpha} \mathbb{E}[e^{-\lambda(X - x)}] \right) \right\}
$$
Where:
- $ \lambda > 0 $ is the risk aversion parameter.
- $ \alpha $ is the significance level.
 
**Interpretation:**  
> *"EVaR provides a tight, conservative bound on extreme losses by accounting for tail risk using exponential decay."*
 
---
 
### 🔍 Summary Table
 
| Measure | Risk Type        | Captures Tail Risk? | Interpretation                         |
|---------|------------------|---------------------|----------------------------------------|
| VaR     | Quantile         | ❌ Not always       | Minimum loss in worst-case percentile  |
| CVaR    | Expected loss    | ✅ Yes              | Average loss beyond VaR                |
| EVaR    | Exponential bound| ✅ Strongly         | Worst-case tail loss, highly conservative |
 
'''

import yfinance as yf
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from datetime import datetime
from tabulate import tabulate  # Import tabulate for better visualization
 
# Define tickers and download data
tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN']
end = datetime.now()
 
print()
print("Today's date:", end.strftime("%Y-%m-%d"))
print("Current location: Hermosillo, Sonora, Mexico")
 
print("Downloading historical stock price data...")
data = yf.download(tickers, start="2022-01-01", end=end)['Close']
print("Download complete.")
 
def calculate_returns(data):
    """Calculates daily returns from adjusted closing prices."""
    if data.empty:
        return pd.DataFrame()
    returns = data.pct_change().dropna()
    return returns
 
def calculate_var(returns, alpha=0.05):
    """Calculates Value at Risk (VaR) using the historical method."""
    if returns.empty:
        return pd.Series()
    return returns.quantile(alpha)
 
def calculate_cvar(returns, alpha=0.05):
    """Calculates Conditional Value at Risk (CVaR)."""
    if returns.empty:
        return pd.Series()
    lower_tail = returns.apply(lambda col: col[col <= col.quantile(alpha)])
    return lower_tail.mean()
 
def calculate_evar(returns, alpha=0.05, lambda_param=1):
    """Calculates Entropic Value at Risk (EVaR)."""
    if returns.empty:
        return pd.Series()
 
    def objective_function(x, r, lambda_param):
        exp_term = np.exp(-lambda_param * (r - x))
        clipped = np.clip(exp_term, 1e-10, 1e10)
        return x + (1 / lambda_param) * np.mean(clipped)
 
    evar_values = []
    for column in returns.columns:
        r = returns[column]
        worst_return = r.min()
        initial_guess = r.quantile(alpha)
        lower_bound = worst_return * 1.5  # Allow buffer beyond worst observed return
        upper_bound = 0.0  # EVaR is a risk measure, should be ≤ 0
 
        result = minimize(
            objective_function,
            x0=[initial_guess],
            args=(r, lambda_param),
            method='L-BFGS-B',
            bounds=[(lower_bound, upper_bound)]
        )
 
        if result.success:
            evar_values.append(result.x[0])
        else:
            print(f"Optimization failed for {column}: {result.message}")
            evar_values.append(np.nan)
    return pd.Series(evar_values, index=returns.columns)
 
if __name__ == "__main__":
    if 'data' in locals() and not data.empty:
        returns = calculate_returns(data)
        if not returns.empty:
            alpha = 0.05  # Confidence level
            lambda_param = 1  # Risk aversion parameter for EVaR
 
            var_values = calculate_var(returns, alpha)
            cvar_values = calculate_cvar(returns, alpha)
            evar_values = calculate_evar(returns, alpha, lambda_param)
 
            results_df = pd.DataFrame({
                'VaR (5%)': var_values,
                'CVaR (5%)': cvar_values,
                'EVaR (5%)': evar_values
            })
 
            # Format the results as percentages with 4 decimals using applymap
            formatted_results_df = results_df.applymap(lambda x: f"{x * 100:.4f}%")
 
            # Print the formatted results using tabulate
            print("\nRisk Measures for Selected Stocks (formatted as %):")
            print(tabulate(formatted_results_df, headers='keys', tablefmt='pretty'))
        else:
            print("Exiting due to empty returns.")
    else:
        print("Exiting because 'data' DataFrame is empty or was not created.")