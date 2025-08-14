from fredapi import Fred
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
 
# Initialize FRED API (replace 'YOUR_API_KEY' with your actual FRED API key)
fred = Fred(api_key='7b9d3b44f362e5b2b0dcc3e4add0801e')
 
# Retrieve China's Real GDP (NGDPRXDCCNA)
gdp_data = fred.get_series('NGDPRXDCCNA')
 
# Retrieve China's Discount Rate (INTDSRCNM193N)
discount_rate_data = fred.get_series('INTDSRCNM193N')
 
# Retrieve China's 3-Month Treasury Bill Rate (IR3TTS01CNM156N)
bond_rate_data = fred.get_series('IR3TTS01CNM156N')
 
# Retrieve China's Inflation Data (CPALTT01CNM657N) - ALREADY A % CHANGE
inflation_data = fred.get_series('CPALTT01CNM657N')
 
# Retrieve China's Effective Exchange Rate (RBCNBIS)
exchange_rate_data = fred.get_series('RBCNBIS')
 
# Convert to DataFrames
gdp_df = pd.DataFrame(gdp_data, columns=['Real GDP'])
discount_rate_df = pd.DataFrame(discount_rate_data, columns=['Discount Rate'])
bond_rate_df = pd.DataFrame(bond_rate_data, columns=['3M Treasury Rate'])
inflation_df = pd.DataFrame(inflation_data, columns=['Inflation (%)'])  # No additional calculation needed
exchange_rate_df = pd.DataFrame(exchange_rate_data, columns=['Exchange Rate'])
 
# Set index names
for df in [gdp_df, discount_rate_df, bond_rate_df, inflation_df, exchange_rate_df]:
    df.index.name = 'Date'
 
# Compute GDP growth rate (quarter-over-quarter % change)
gdp_df['GDP Growth (%)'] = gdp_df['Real GDP'].pct_change() * 100
 
# Compute Exchange Rate change (% change)
exchange_rate_df['Exchange Rate Change (%)'] = exchange_rate_df['Exchange Rate'].pct_change() * 100
 
# Merge all datasets
df = gdp_df[['GDP Growth (%)']].join([
    discount_rate_df,
    bond_rate_df,
    inflation_df,  # No transformation needed
    exchange_rate_df[['Exchange Rate Change (%)']]
], how='outer')
 
# Drop NaN values
df.dropna(inplace=True)
 
# Reset index for plotting
df_reset = df.reset_index()
 
# Create subplot with secondary y-axis
fig = make_subplots(specs=[[{"secondary_y": True}]])
 
# Add traces for left y-axis
fig.add_trace(go.Scatter(x=df_reset['Date'], y=df_reset['GDP Growth (%)'], name='GDP Growth (%)', mode='lines'), secondary_y=False)
fig.add_trace(go.Scatter(x=df_reset['Date'], y=df_reset['Discount Rate'], name='Discount Rate', mode='lines'), secondary_y=False)
fig.add_trace(go.Scatter(x=df_reset['Date'], y=df_reset['3M Treasury Rate'], name='3M Treasury Rate', mode='lines'), secondary_y=False)
fig.add_trace(go.Scatter(x=df_reset['Date'], y=df_reset['Exchange Rate Change (%)'], name='Exchange Rate Change (%)', mode='lines', line=dict(color='green', dash='dash')), secondary_y=False)
 
# Add trace for right y-axis (Inflation)
fig.add_trace(go.Scatter(x=df_reset['Date'], y=df_reset['Inflation (%)'], name='Inflation (%)', mode='lines', line=dict(color='red', dash='dot')), secondary_y=True)
 
# Set titles and axis labels
fig.update_layout(
    title="China's Macro-Financial Indicators",
    xaxis_title="Date",
    yaxis_title="Percentage (GDP Growth, Discount Rate, 3M Rate, Exchange Rate Change)",
    yaxis2_title="Inflation (%)",
    legend_title="Indicator",
    template="plotly_white"
)
 
# Show plot
fig.show()