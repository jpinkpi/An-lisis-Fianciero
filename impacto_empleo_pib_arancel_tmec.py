#Impacto de los aranceles aplicados en la región T-MEC en la taza de empleo
import numpy as np
import pandas as pd
import pandas_datareader.data as web
import datetime
import plotly.express as px
import plotly.graph_objects as go
 
 
def trade_impact_model(trade_data, tariff_changes, elasticities, gdp_trade_elasticity, employment_trade_elasticity):
    """
    Estimates the impact of tariffs on trade flows, prices, welfare, GDP, and employment.
 
    Parameters:
    trade_data (DataFrame): Columns - ['Country', 'Partner', 'Trade Flow', 'Tariff Rate']
    tariff_changes (dict): Key = (Exporter, Importer), Value = New Tariff Rate
    elasticities (dict): Key = 'price' for price elasticity of demand, 'trade' for trade elasticity
    gdp_trade_elasticity (float): Percentage change in GDP per 1% change in trade volume
    employment_trade_elasticity (float): Percentage change in employment per 1% change in trade volume
 
    Returns:
    DataFrame: Updated trade flows, price changes, estimated welfare effects, GDP, and employment impacts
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
 
        # GDP impact estimation
        trade_flow_change_pct = (
            (updated_data.loc[mask, 'Trade Flow Change'] - updated_data.loc[mask, 'Trade Flow']) / updated_data.loc[mask, 'Trade Flow']
        )
        updated_data.loc[mask, 'GDP Impact'] = trade_flow_change_pct * gdp_trade_elasticity
 
        # Employment impact estimation
        updated_data.loc[mask, 'Employment Impact'] = trade_flow_change_pct * employment_trade_elasticity
 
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
 
# GDP and employment elasticities
gdp_trade_elasticity = 0.5  # GDP changes 0.5% for every 1% trade change
employment_trade_elasticity = 0.7  # Employment changes 0.7% for every 1% trade change
 
# Compute impact
result = trade_impact_model(data, tariff_changes, elasticities, gdp_trade_elasticity, employment_trade_elasticity)
 
# Plot GDP and employment impact
fig4 = go.Figure()
fig4.add_trace(go.Bar(x=result['Partner'], y=result['GDP Impact'], name='GDP Impact'))
fig4.add_trace(go.Bar(x=result['Partner'], y=result['Employment Impact'], name='Employment Impact'))
fig4.update_layout(title='Estimated GDP and Employment Impact from Tariff Changes', xaxis_title='Trade Partner', yaxis_title='Impact (%)', barmode='group', template='plotly_dark')
fig4.show()