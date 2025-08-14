'''
Explicación:
Medidas de riesgo basadas en desviación estándar
### 📉 Risk Measures for Financial Returns
 
#### 1. **MV: Standard Deviation (Volatility)**
- **Formula**:  
 $$
  \text{MV} = \sigma = \sqrt{\frac{1}{N - 1} \sum_{i=1}^{N} (r_i - \bar{r})^2}
  $$
- **Explanation**: Standard deviation measures the total variability of returns around their mean. It is the most widely used measure of risk in finance.
- **Interpretation**: A higher standard deviation indicates higher volatility and thus greater risk.
 
---
 
#### 2. **MAD: Mean Absolute Deviation**
- **Formula**:  
  $$
  \text{MAD} = \frac{1}{N} \sum_{i=1}^{N} |r_i - \bar{r}|
  $$
- **Explanation**: MAD calculates the average absolute deviation of returns from the mean.
- **Interpretation**: Less sensitive to extreme outliers than standard deviation. Lower MAD implies more stable returns.
 
---
 
#### 3. **MSV: Semi Standard Deviation (Downside Risk)**
- **Formula**:  
  $$
  \text{MSV} = \sqrt{\frac{1}{N_- - 1} \sum_{r_i < \bar{r}} (r_i - \bar{r})^2}
  $$
  where \( N_- \) is the number of returns less than the mean.
- **Explanation**: This measures only the downside variability — i.e., how far negative returns deviate below the average.
- **Interpretation**: Useful for risk-averse investors. Lower MSV means fewer or smaller downside surprises.
 
---

'''


import yfinance as yf
import pandas as pd
import numpy as np
from tabulate import tabulate
from datetime import datetime
 
 
 
# Define tickers and download data
tickers = ['TSLA', 'MSFT', 'V', 'WBA']
 
end=datetime.now()
 
# Download historical stock prices
data = yf.download(tickers, start="2022-01-01", end=end)['Close']
#end = date.today()
print()
print("Today's date:", end)
 
# Calculate daily returns
returns = data.pct_change().dropna()
 
# Initialize results dictionary
risk_measures = {'Ticker': [], 'MV (Std Dev)': [], 'MAD (Mean Abs. Dev.)': [], 'MSV (Semi-Std)': []}
 
# Compute risk measures
for ticker in tickers:
    ret = returns[ticker]
 
    mv = ret.std()
    mad = np.mean(np.abs(ret - np.mean(ret)))  # Manually compute MAD
    msv = ret[ret < 0].std()  # Semi-standard deviation (downside std dev)
 
    risk_measures['Ticker'].append(ticker)
    risk_measures['MV (Std Dev)'].append(mv)
    risk_measures['MAD (Mean Abs. Dev.)'].append(mad)
    risk_measures['MSV (Semi-Std)'].append(msv)
 
# Create DataFrame
risk_df = pd.DataFrame(risk_measures)
 
# Display in table format
print()
print("Risk Measures:")
print(tabulate(risk_df, headers='keys', tablefmt='github', floatfmt=".4f"))