
import warnings
warnings.filterwarnings('ignore')
 
import pandas as pd
import yfinance as yf
from pandas_datareader import data as web
from statsmodels.tsa.regime_switching.markov_regression import MarkovRegression
from statsmodels.tsa.stattools import grangercausalitytests
import datetime
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
 
# Set start and end dates
start_date = datetime.datetime(1990, 1, 1)
end_date = datetime.datetime.now()
 
# Retrieve Macroeconomic Data from FRED
gdp_data = web.DataReader('GDPC1', 'fred', start_date, end_date)
interest_rate_data = web.DataReader('FEDFUNDS', 'fred', start_date, end_date)
 
# Resample to Monthly Data
gdp_data = gdp_data['GDPC1'].resample('ME').ffill().diff().dropna()
interest_rate_data = interest_rate_data['FEDFUNDS'].resample('ME').ffill().diff().dropna()
 
# Retrieve Stock Data from Yahoo Finance
stocks = ["TSLA", "MSFT", "V", "WBA"]
stock_data = yf.download(stocks, start=start_date, end=end_date, progress=False)['Close']
 
# Compute Monthly Returns
returns = stock_data.resample('ME').ffill().pct_change().dropna()
 
# Align All Data into a Single DataFrame
data = pd.DataFrame({
    'TSLA': returns['TSLA'],
    'MSFT': returns['MSFT'],
    'V': returns['V'],
    'WBA': returns['WBA'],
    'GDP_Growth': gdp_data,
    'Interest_Rate': interest_rate_data
}).dropna()
 
# Fit Markov Switching Model for Market Regimes
regime_models = {}
regime_probabilities = {}
 
for stock in stocks:
    model = MarkovRegression(data[stock], k_regimes=2, trend='c', switching_variance=True)
    result = model.fit()
    regime_models[stock] = result
    regime_probabilities[stock] = result.smoothed_marginal_probabilities[1]  # Prob of Bull Market
 
# Define Bull/Bear Market Threshold
def classify_market(prob, threshold=0.5):
    return np.where(prob > threshold, 'Bull', 'Bear')
 
market_regimes = {stock: classify_market(regime_probabilities[stock]) for stock in stocks}
data['Market_Regime'] = market_regimes['TSLA']  # Use AAPL as the primary market regime indicator
 
# Granger Causality Test for Each Regime
def granger_causality_by_regime(data, regime_col, dep_var, indep_var, max_lag=5):
    results = {}
    for regime in ['Bull', 'Bear']:
        subset = data[data[regime_col] == regime][[dep_var, indep_var]].dropna()
        if len(subset) > max_lag:
            try:
                test_result = grangercausalitytests(subset, max_lag, verbose=False)
                p_values = {lag: test_result[lag][0]['ssr_chi2test'][1] for lag in range(1, max_lag+1)}
                results[regime] = p_values
            except Exception as e:
                results[regime] = str(e)
        else:
            results[regime] = 'Insufficient Data'
    return results
 
# Run Granger Tests
gc_results = {}
for stock in stocks:
    gc_results[stock] = {
        'GDP_Growth': granger_causality_by_regime(data, 'Market_Regime', stock, 'GDP_Growth'),
        'Interest_Rate': granger_causality_by_regime(data, 'Market_Regime', stock, 'Interest_Rate')
    }
 
# Function to flag significance with "✅" or "X"
def flag_p_value(p):
    return "✅" if p <= 0.05 else "X"
 
# Granger Causality Tabulation with Flags
def tabulate_gc_results(gc_results):
    for stock, results in gc_results.items():
        print(f"\nGranger Causality Results for {stock}:")
        for var, regime_results in results.items():
            print(f"  {var}:")
            for regime, p_values in regime_results.items():
                print(f"    {regime} Market:")
                if isinstance(p_values, dict):
                    for lag, p_val in p_values.items():
                        significance = flag_p_value(p_val)
                        print(f"      Lag {lag}: p-value = {p_val:.4f} [{significance}]")
                else:
                    print(f"      {p_values}")
 
# Run Granger Tests and Print Results
tabulate_gc_results(gc_results)
 
# Plotting with Plotly
fig = make_subplots(rows=len(stocks), cols=1, subplot_titles=[f'{stock} Bull Market Probability' for stock in stocks])
 
for i, stock in enumerate(stocks, 1):
    fig.add_trace(go.Scatter(x=data.index, y=regime_probabilities[stock], mode='lines', name=f'{stock} Bull Probability'), row=i, col=1)
    fig.add_hline(y=0.5, line_dash="dash", line_color="black", row=i, col=1)
 
fig.update_layout(height=400 * len(stocks), title_text="Market Regime Probabilities (Bull vs. Bear)", showlegend=False)
fig.update_xaxes(title_text="Date", row=len(stocks), col=1)
fig.update_yaxes(title_text="Probability", row=1, col=1)
 
fig.show()