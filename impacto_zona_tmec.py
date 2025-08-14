#Tarea del 19 de marzi del 25 
import numpy as np
import pandas as pd
import pandas_datareader.data as web
import datetime
import plotly.express as px
 
 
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
 
data = pd.DataFrame({
    'Country': ['USA', 'USA', 'Canada', 'Mexico'],
    'Partner': ['Canada', 'Mexico', 'USA', 'USA'],
    'Trade Flow': [data_fred['USA-Canada Imports'].iloc[-1, 0],
                   data_fred['USA-Mexico Imports'].iloc[-1, 0],
                   data_fred['USA-Canada Exports'].iloc[-1, 0],
                   data_fred['USA-Mexico Exports'].iloc[-1, 0]],
    'Tariff Rate': [0.05, 0.04, 0.02, 0.03]  # Placeholder tariff rates
})
 
tariff_changes = {('USA', 'Canada'): 0.075, ('USA', 'Mexico'): 0.05, ('Canada', 'USA'): 0.05, ('Mexico', 'USA'): 0.06}
 
elasticities = {'trade': 1.5, 'price': 0.3}
 
# Compute impact
result = trade_impact_model(data, tariff_changes, elasticities)
print(round(result,2))
 
# Plot trade flow changes
fig1 = px.bar(result, x='Partner', y=['Trade Flow', 'Trade Flow Change'], color='Country',
             barmode='group', title='Impact of Tariff Changes on Trade Flows')
fig1.show()
 
# Plot tariff revenue changes
fig2 = px.bar(result, x='Partner', y='Tariff Revenue Change', color='Country',
              title='Tariff Revenue Changes')
fig2.show()
 
# Plot consumer surplus loss
fig3 = px.bar(result, x='Partner', y='Consumer Surplus Loss', color='Country',
              title='Consumer Surplus Loss Due to Tariff Changes')
fig3.show()
 
# Plot price changes
fig4 = px.bar(result, x='Partner', y='Price Change', color='Country',
              title='Price Changes Due to Tariff Adjustments')
fig4.show()
