#Analisis fianciero 6 de feb
import os
import pandas as pd
import pandas_datareader.data as web
import plotly.express as px
from fredapi import Fred
import seaborn as sns 
from matplotlib import pyplot as plt
import plotly.graph_objects as go

fred = Fred(api_key="445ecfe086d24aae597b70b5e2507e06")

#Inversion privada a bienes de capital 
# Define FRED series IDs for each country
series_ids = {
    'USA': 'NAEXKP04USQ657S',
    'Mexico': 'NAEXKP04MXQ657S',
    'Canada': 'NAEXKP04CAQ657S'
}
 
# Fetch data from FRED
df_list = []
for country, series_id in series_ids.items():
    df = web.DataReader(series_id, 'fred')
    df.columns = [country]
    df_list.append(df)
 
# Combine data into a single DataFrame
data = pd.concat(df_list, axis=1)
 
# Reset index for easier plotting
data.reset_index(inplace=True)
 
# Convert to long format for Plotly
data_melted = data.melt(id_vars='DATE', var_name='Country', value_name='Growth Rate')
 
# Plot the data using Plotly
fig = px.line(data_melted, x='DATE', y='Growth Rate', color='Country',
              title='Quarterly Growth Rates of Gross Fixed Capital Formation',
              labels={'DATE': 'Date', 'Growth Rate': 'Growth Rate (%)'},
              template='plotly_dark')
 
fig.show()


#Gasto Gubernamental
series_ids = {
    'USA': 'USAGFCEQDSNAQ',  # Real Government Final Consumption (USA)
    'Mexico': 'NAEXKP03MXQ189S',  # Real Government Final Consumption (Mexico)
    'Canada': 'CANGFCEQDSNAQ'  # Real Government Final Consumption (Canada)
}
 
gov_exp_data = {}
for country, series_id in series_ids.items():
    gov_exp_data[country] = fred.get_series(series_id)
 
# Convert to DataFrame
df = pd.DataFrame(gov_exp_data)
df.index = pd.to_datetime(df.index)
 
# Limit the data to start from April 2009
df = df[df.index >= pd.Timestamp('2009-04-01')]
 
# Retrieve exchange rates for Canada and Mexico (Quarterly)
exchange_rates = {
    'Canada': 'IR14270',  # Canada to USD exchange rate
    'Mexico': 'IR14260'   # Mexico to USD exchange rate
}
 
exchange_rate_data = {}
for country, series_id in exchange_rates.items():
    exchange_rate_data[country] = fred.get_series(series_id)
 
# Resample exchange rate data to match the quarterly frequency of government expenditure data
for country, rate_series in exchange_rate_data.items():
    rate_series_resampled = rate_series.resample('Q').last()  # Resample to quarterly
    exchange_rate_data[country] = rate_series_resampled.reindex(df.index, method='ffill')  # Align and forward-fill
 
# Convert Canada and Mexico expenditure levels to USD
for country in ['Canada', 'Mexico']:
    df[country] = df[country] / exchange_rate_data[country].values  # Adjust for exchange rate
 
# Calculate growth rates (Quarter-over-Quarter % change)
df = df.pct_change() * 100  # Convert to percentage growth rates
 
# Drop the first row with NaN values after pct_change
df = df.dropna()
 
# Plot using Plotly
fig = go.Figure()
for country in df.columns:
    fig.add_trace(go.Scatter(x=df.index, y=df[country], mode='lines', name=country))
 
fig.update_layout(
    title='Quarterly Growth Rate of Real Government Final Consumption (Converted to USD)',
    xaxis_title='Date',
    yaxis_title='Growth Rate (%)',
    template='plotly_dark'
)
 
fig.show()