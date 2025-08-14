from yahooquery import Ticker
import pandas as pd
import numpy as np
import plotly.graph_objects as go
 
# --- CONFIG ---
ticker_symbol = "AAPL"
num_future_quarters = 4
 
# --- FETCH DATA ---
ticker = Ticker(ticker_symbol)
income_stmt = ticker.income_statement(frequency='q')
revenue_df = income_stmt[['asOfDate', 'TotalRevenue']].dropna().sort_values('asOfDate')
revenue_df['asOfDate'] = pd.to_datetime(revenue_df['asOfDate'])
revenue_df['Quarter_Num'] = range(len(revenue_df))
revenue_df['Revenue_Millions'] = revenue_df['TotalRevenue'] / 1_000_000
 
# --- REGRESSION ---
z = np.polyfit(revenue_df['Quarter_Num'], revenue_df['Revenue_Millions'], 1)
p = np.poly1d(z)
slope, intercept = z
equation = f"y = {slope:,.2f}x + {intercept:,.2f} (Millions USD)"
 
# --- FORECAST ---
last_index = revenue_df['Quarter_Num'].iloc[-1]
future_quarters = [last_index + i for i in range(1, num_future_quarters + 1)]
future_dates = pd.date_range(start=revenue_df['asOfDate'].iloc[-1] + pd.DateOffset(months=3),
                             periods=num_future_quarters, freq='QE')
future_revenue = [p(x) for x in future_quarters]
 
forecast_df = pd.DataFrame({
    'asOfDate': future_dates,
    'Quarter_Num': future_quarters,
    'Revenue_Millions': future_revenue
})
 
# --- MERGE ---
full_df = pd.concat([revenue_df[['asOfDate', 'Quarter_Num', 'Revenue_Millions']], forecast_df])
 
# --- COMPANY NAME ---
try:
    company_name = ticker.summary_detail[ticker_symbol]['longName']
except:
    company_name = ticker_symbol
 
# --- PLOTLY CHART ---
fig = go.Figure()
 
# Actual revenue
fig.add_trace(go.Scatter(
    x=revenue_df['asOfDate'],
    y=revenue_df['Revenue_Millions'],
    mode='lines+markers',
    name='Actual Revenue',
    line=dict(color='blue')
))
 
# Forecasted revenue
fig.add_trace(go.Scatter(
    x=forecast_df['asOfDate'],
    y=forecast_df['Revenue_Millions'],
    mode='lines+markers',
    name='Forecasted Revenue',
    line=dict(color='green', dash='dash')
))
 
# Trend line
fig.add_trace(go.Scatter(
    x=full_df['asOfDate'],
    y=p(full_df['Quarter_Num']),
    mode='lines',
    name='Trend Line',
    line=dict(color='red', dash='dot')
))
 
# Equation annotation
fig.add_annotation(
    x=revenue_df['asOfDate'].iloc[int(len(revenue_df)/3)],
    y=max(revenue_df['Revenue_Millions']) * 0.95,
    text=equation,
    showarrow=False,
    font=dict(color='red', size=12)
)
 
# Layout
fig.update_layout(
    title=f"{company_name} Quarterly Revenue Trend & Forecast (Millions USD)",
    xaxis_title="Quarter",
    yaxis_title="Revenue (Millions USD)",
    legend=dict(x=0.01, y=0.99),
    hovermode="x unified",
    template="plotly_white"
)
 
fig.show()


'''
Tickers :
"TSLA"
"MSFT"
"V"
"WBA"
'''