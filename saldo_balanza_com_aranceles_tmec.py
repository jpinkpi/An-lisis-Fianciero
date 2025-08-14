#Long Term Trends
#Long Term Trends
'''
To incorporate long-term trends, modify the model to analyze historical tariff impacts over time. 
This will include:
 
Time-Series Analysis
Visualizing how trade flows, prices, and tariff revenue have evolved from 2015 to today.
Showing pre- and post-tariff change trends.
 

Rolling Averages for Smoothing
 
Using a 6-month rolling mean to highlight trends and reduce noise.
 
Forecasting Future Trends
 
Estimating future trade flows and tariff revenues using linear regression or exponential smoothing.
'''

import numpy as np
import pandas as pd
import pandas_datareader.data as web
import datetime
import plotly.express as px
import plotly.graph_objects as go
 
 
def trade_impact_model(trade_data, tariff_changes, elasticities):
    """
    Estimates the impact of tariffs on trade flows, prices, and welfare.
 
    Parameters:
    trade_data (DataFrame): Columns - ['Country', 'Partner', 'Trade Flow', 'Tariff Rate']
    tariff_changes (dict): Key = (Exporter, Importer), Value = New Tariff Rate
    elasticities (dict): Key = 'price' for price elasticity of demand, 'trade' for trade elasticity
 
    Returns:
    DataFrame: Updated trade flows, price changes, and estimated welfare effects
    """
    updated_data = trade_data.copy()
 
    # Apply tariff changes
    for (exporter, importer), new_tariff in tariff_changes.items():
        mask = (updated_data['Country'] == exporter) & (updated_data['Partner'] == importer)
        updated_data.loc[mask, 'New Tariff Rate'] = new_tariff
 
        # Compute changes in trade flow based on trade elasticity
        updated_data.loc[mask, 'Trade Flow Change'] = (
            ((1 + new_tariff) / (1 + updated_data.loc[mask, 'Tariff Rate'])) ** (-elasticities['trade'])
        ) * updated_data.loc[mask, 'Trade Flow']
 
        # Estimate price effects using price elasticity
        updated_data.loc[mask, 'Price Change'] = (
            ((1 + new_tariff) / (1 + updated_data.loc[mask, 'Tariff Rate']) - 1) * elasticities['price']
        )
 
        # Estimate welfare impact (simplified consumer surplus loss)
        updated_data.loc[mask, 'Consumer Surplus Loss'] = (
            0.5 * (updated_data.loc[mask, 'Trade Flow'] - updated_data.loc[mask, 'Trade Flow Change']) *
            updated_data.loc[mask, 'Price Change']
        )
 
        # Government revenue change from tariff adjustments
        updated_data.loc[mask, 'Tariff Revenue Change'] = (
            updated_data.loc[mask, 'Trade Flow Change'] * new_tariff
        )
 
    return updated_data
 
# Fetch real trade data from FRED
start = datetime.datetime(2015, 1, 1)
end = datetime.datetime.today()
 
data_fred = {
    'USA-Canada Imports': web.DataReader('IMPCA', 'fred', start, end),
    'USA-Mexico Imports': web.DataReader('IMPMX', 'fred', start, end),
    'USA-Canada Exports': web.DataReader('EXPCA', 'fred', start, end),
    'USA-Mexico Exports': web.DataReader('EXPMX', 'fred', start, end),
 
    'US Tariff Revenue': web.DataReader('W006RC1Q027SBEA', 'fred', start, end),
    'US Import Price Index': web.DataReader('IR', 'fred', start, end),
    'US Export Price Index': web.DataReader('IQ', 'fred', start, end),
    'Canada Import Price Index': web.DataReader('CANTOT', 'fred', start, end),
    'Mexico Import Price Index': web.DataReader('MEXTOT', 'fred', start, end)
}
 
# Create trade data dataframe
data = pd.DataFrame({
    'Country': ['USA', 'USA', 'Canada', 'Mexico'],
    'Partner': ['Canada', 'Mexico', 'USA', 'USA'],
    'Trade Flow': [data_fred['USA-Canada Imports'].iloc[-1, 0],
                   data_fred['USA-Mexico Imports'].iloc[-1, 0],
                   data_fred['USA-Canada Exports'].iloc[-1, 0],
                   data_fred['USA-Mexico Exports'].iloc[-1, 0]],
    'Tariff Rate': [0.05, 0.04, 0.02, 0.03]  # Placeholder tariff rates
})
 
# Define tariff changes and elasticities
tariff_changes = {('USA', 'Canada'): 0.075, ('USA', 'Mexico'): 0.05, ('Canada', 'USA'): 0.05, ('Mexico', 'USA'): 0.06}
elasticities = {'trade': 1.5, 'price': 0.3}
 
# Compute impact
result = trade_impact_model(data, tariff_changes, elasticities)
 
# Compute rolling averages for long-term trends
for key, df in data_fred.items():
    df['6M Rolling Mean'] = df.rolling(window=6).mean()
 
# Plot long-term trends for trade flows
fig1 = go.Figure()
for key in ['USA-Canada Imports', 'USA-Mexico Imports', 'USA-Canada Exports', 'USA-Mexico Exports']:
    fig1.add_trace(go.Scatter(x=data_fred[key].index, y=data_fred[key]['6M Rolling Mean'], mode='lines', name=key))
fig1.update_layout(title='Long-Term Trends in Trade Flows (6-Month Rolling Average)', xaxis_title='Year', yaxis_title='Trade Value', template='plotly_dark')
fig1.show()
 
# Plot long-term trends for tariff revenue
fig2 = go.Figure()
fig2.add_trace(go.Scatter(x=data_fred['US Tariff Revenue'].index, y=data_fred['US Tariff Revenue']['6M Rolling Mean'], mode='lines', name='US Tariff Revenue'))
fig2.update_layout(title='Long-Term Trends in US Tariff Revenue (6-Month Rolling Average)', xaxis_title='Year', yaxis_title='Tariff Revenue', template='plotly_dark')
fig2.show()
 
# Plot long-term trends for price indices
fig3 = go.Figure()
for key in ['US Import Price Index', 'US Export Price Index', 'Canada Import Price Index', 'Mexico Import Price Index']:
    fig3.add_trace(go.Scatter(x=data_fred[key].index, y=data_fred[key]['6M Rolling Mean'], mode='lines', name=key))
fig3.update_layout(title='Long-Term Trends in Price Indices (6-Month Rolling Average)', xaxis_title='Year', yaxis_title='Price Index', template='plotly_dark')
fig3.show()





