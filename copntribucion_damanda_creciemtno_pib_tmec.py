import pandas as pd
import pandas_datareader.data as web
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
from fredapi import Fred

# Define start and end dates
start_date = datetime(2022, 1, 1)
end_date = datetime.now()
 
# Fetch GDP and its components from FRED for Mexico with error handling
try:
    gdp = web.DataReader("NGDPRSAXDCMXQ", "fred", start_date, end_date)  # Real GDP (millions MXN)
    priv_consumption = web.DataReader("NAEXKP02MXQ189S", "fred", start_date, end_date)  # Real Private Consumption (MXN)
    govt_consumption = web.DataReader("NAEXKP03MXQ189S", "fred", start_date, end_date)  # Real Government Expenditure (MXN)
    investment = web.DataReader("NAEXKP04MXQ189S", "fred", start_date, end_date)  # Real Fixed Capital (MXN)
    exports = web.DataReader("NXRSAXDCMXQ", "fred", start_date, end_date)  # Real Exports (millions MXN)
    imports = web.DataReader("NMRSAXDCMXQ", "fred", start_date, end_date)  # Real Imports (millions MXN)
except Exception as e:
    print(f"Error fetching data from FRED: {e}")
    exit()
 
# Convert variables in millions of MXN to plain MXN (same unit as GDP)
variables_to_convert = [gdp, exports, imports]
for df in variables_to_convert:
    df[df.columns[0]] *= 1000000
 
# Combine into a single DataFrame
data = pd.concat([
    gdp.rename(columns={'NGDPRSAXDCMXQ': 'GDP'}),
    priv_consumption.rename(columns={'NAEXKP02MXQ189S': 'Consumption'}),
    govt_consumption.rename(columns={'NAEXKP03MXQ189S': 'Govt_Spending'}),
    investment.rename(columns={'NAEXKP04MXQ189S': 'Investment'}),
    exports.rename(columns={'NXRSAXDCMXQ': 'Exports'}),
    imports.rename(columns={'NMRSAXDCMXQ': 'Imports'}),
], axis=1)
 
# Fill missing values and drop any remaining NaNs
data = data.fillna(method='ffill').dropna()
 
# Reset the index and rename 'DATE' to 'Year'
data = data.reset_index()
data.rename(columns={'DATE': 'Year'}, inplace=True)
 
# Ensure 'Year' is in datetime format
data['Year'] = pd.to_datetime(data['Year'])
 
# Calculate GDP growth rate
data['GDP_Growth'] = data['GDP'].pct_change() * 100
 
# Calculate growth rates for components
components = ['Consumption', 'Investment', 'Govt_Spending', 'Exports', 'Imports']
for comp in components:
    data[f'{comp}_Growth'] = data[comp].pct_change() * 100
 
# Calculate weights (component shares in GDP) as percentages
for comp in components:
    data[f'{comp}_Weight'] = (data[comp] / data['GDP']) * 100  # Normalize to %
 
# Verify that weights sum to ~100% for each observation
data['Total_Weight'] = sum(data[f'{comp}_Weight'] for comp in components)
if not data['Total_Weight'].between(99, 101).all():
    print("Warning: Total weights are not summing to 100%. Please check the data.")
 
# Recalculate contributions to GDP growth
for comp in ['Consumption', 'Investment', 'Govt_Spending']:
    data[f'{comp}_Contribution'] = (data[f'{comp}_Weight'] / 100) * data[f'{comp}_Growth']
 
# Calculate Net Exports and its contribution
data['Net_Exports'] = data['Exports'] - data['Imports']
data['Net_Exports_Weight'] = (data['Net_Exports'] / data['GDP']) * 100  # Convert to percentage
data['Net_Exports_Contribution'] = (data['Net_Exports_Weight'] / 100) * (data['Exports_Growth'] - data['Imports_Growth'])
 
# Define the contributions for visualization
contributions = ['Consumption_Contribution', 'Investment_Contribution', 'Govt_Spending_Contribution', 'Net_Exports_Contribution']
 
# Drop rows with NaN contributions
plot_data = data.dropna(subset=contributions + ['GDP_Growth'])
 
# Melt the data for stacked bar chart
melted_data = plot_data.melt(
    id_vars='Year',
    value_vars=contributions,
    var_name='Component',
    value_name='Contribution'
)
 
# Create a bar plot for contributions
fig = px.bar(
    melted_data,
    x='Year', y='Contribution', color='Component',
    title='Contribuciones al Crecimiento del PIB de México',
    labels={'Year': 'Año', 'Contribution': 'Contribución (%)'},
    barmode='stack'
)
 
# Add GDP Growth as a line plot on the same y-axis
fig.add_scatter(
    x=plot_data['Year'],
    y=plot_data['GDP_Growth'],
    mode='lines+markers',
    name='GDP Growth',
    line=dict(color='black')
)
 
# Update layout to ensure no "k" is shown in the y-axis
fig.update_layout(
    yaxis_title='Contribución (%)',
    yaxis_tickformat=".1f",  # Remove "k" formatting
    showlegend=True
)
 
# Show the plot
fig.show()
 
# Print the last few rows of the DataFrame
print(data.tail())



#Contributions to Canada ’s GDP Growth

 
# Define start and end dates
start_date = datetime(2022, 1, 1)
end_date = datetime.now()
 
# Fetch GDP and its components from FRED for Canada with error handling
try:
    gdp = web.DataReader("NGDPRSAXDCCAQ", "fred", start_date, end_date)  # Real GDP (millions CAD)
    personal_consumption = web.DataReader("NCRSAXDCCAQ", "fred", start_date, end_date)  # Real Final Consumption (millions CAD)
    govt_consumption = web.DataReader("NCGGRSAXDCCAQ", "fred", start_date, end_date)  # Real Government Expenditure (millions CAD)
    investment = web.DataReader("NAEXKP04CAQ189S", "fred", start_date, end_date)  # Real Fixed Capital (CAD)
    exports = web.DataReader("NXRSAXDCCAQ", "fred", start_date, end_date)  # Real Exports (millions CAD)
    imports = web.DataReader("NAEXKP07CAQ652S", "fred", start_date, end_date)  # Real Imports (CAD)
except Exception as e:
    print(f"Error fetching data from FRED: {e}")
    exit()
 
# Convert variables in millions of CAD to plain CAD (same unit as GDP)
variables_to_convert = [gdp, personal_consumption, govt_consumption, exports]
for df in variables_to_convert:
    df[df.columns[0]] *= 1000000
 
# Combine into a single DataFrame
data = pd.concat([
    gdp.rename(columns={'NGDPRSAXDCCAQ': 'GDP'}),
    personal_consumption.rename(columns={'NCRSAXDCCAQ': 'Consumption'}),
    govt_consumption.rename(columns={'NCGGRSAXDCCAQ': 'Govt_Spending'}),
    investment.rename(columns={'NAEXKP04CAQ189S': 'Investment'}),
    exports.rename(columns={'NXRSAXDCCAQ': 'Exports'}),
    imports.rename(columns={'NAEXKP07CAQ652S': 'Imports'}),
], axis=1)
 
# Fill missing values and drop any remaining NaNs
data = data.fillna(method='ffill').dropna()
 
# Reset the index and rename 'DATE' to 'Year'
data = data.reset_index()
data.rename(columns={'DATE': 'Year'}, inplace=True)
 
# Ensure 'Year' is in datetime format
data['Year'] = pd.to_datetime(data['Year'])
 
# Calculate GDP growth rate
data['GDP_Growth'] = data['GDP'].pct_change() * 100
 
# Calculate growth rates for components
components = ['Consumption', 'Investment', 'Govt_Spending', 'Exports', 'Imports']
for comp in components:
    data[f'{comp}_Growth'] = data[comp].pct_change() * 100
 
# Calculate weights (component shares in GDP) as percentages
for comp in components:
    data[f'{comp}_Weight'] = (data[comp] / data['GDP']) * 100  # Normalize to %
 
# Verify that weights sum to ~100% for each observation
data['Total_Weight'] = sum(data[f'{comp}_Weight'] for comp in components)
if not data['Total_Weight'].between(99, 101).all():
    print("Warning: Total weights are not summing to 100%. Please check the data.")
 
# Recalculate contributions to GDP growth
for comp in ['Consumption', 'Investment', 'Govt_Spending']:
    data[f'{comp}_Contribution'] = (data[f'{comp}_Weight'] / 100) * data[f'{comp}_Growth']
 
# Calculate Net Exports and its contribution
data['Net_Exports'] = data['Exports'] - data['Imports']
data['Net_Exports_Weight'] = (data['Net_Exports'] / data['GDP']) * 100  # Convert to percentage
data['Net_Exports_Contribution'] = (data['Net_Exports_Weight'] / 100) * (data['Exports_Growth'] - data['Imports_Growth'])
 
# Define the contributions for visualization
contributions = ['Consumption_Contribution', 'Investment_Contribution', 'Govt_Spending_Contribution', 'Net_Exports_Contribution']
 
# Drop rows with NaN contributions
plot_data = data.dropna(subset=contributions + ['GDP_Growth'])
 
# Melt the data for stacked bar chart
melted_data = plot_data.melt(
    id_vars='Year',
    value_vars=contributions,
    var_name='Component',
    value_name='Contribution'
)
 
# Create a bar plot for contributions
fig = px.bar(
    melted_data,
    x='Year', y='Contribution', color='Component',
    title='Contribuciones al Crecimiento del PIB de Canadá',
    labels={'Year': 'Años', 'Contribution': 'Contribución (%)'},
    barmode='stack'
)
 
# Add GDP Growth as a line plot on the same y-axis
fig.add_scatter(
    x=plot_data['Year'],
    y=plot_data['GDP_Growth'],
    mode='lines+markers',
    name='GDP Growth',
    line=dict(color='black')
)
 
# Update layout to ensure no "k" is shown in the y-axis
fig.update_layout(
    yaxis_title='Contribution (%)',
    yaxis_tickformat=".1f",  # Remove "k" formatting
    showlegend=True
)
 
# Show the plot
fig.show()
 
# Print the last few rows of the DataFrame
print(data.tail())


#Contributions to USA’s GDP Growth


# Define start and end dates
start_date = datetime(2022, 1, 1)
end_date = datetime.now()
 
# Fetch GDP and its components from FRED with error handling
try:
    gdp = web.DataReader("GDPC1", "fred", start_date, end_date)  # GDP in constant prices
    personal_consumption = web.DataReader("PCECC96", "fred", start_date, end_date)  # Consumption
    govt_consumption = web.DataReader("GCEC1", "fred", start_date, end_date)  # Government spending
    investment = web.DataReader("FPIC1", "fred", start_date, end_date)  # Fixed capital investment
    exports = web.DataReader("EXPGSC1", "fred", start_date, end_date)  # Exports
    imports = web.DataReader("IMPGSC1", "fred", start_date, end_date)  # Imports
except Exception as e:
    print(f"Error fetching data from FRED: {e}")
    exit()
 
# Combine into a single DataFrame
data = pd.concat([
    gdp.rename(columns={'GDPC1': 'GDP'}),
    personal_consumption.rename(columns={'PCECC96': 'Consumption'}),
    govt_consumption.rename(columns={'GCEC1': 'Govt_Spending'}),
    investment.rename(columns={'FPIC1': 'Investment'}),
    exports.rename(columns={'EXPGSC1': 'Exports'}),
    imports.rename(columns={'IMPGSC1': 'Imports'}),
], axis=1)
 
# Fill missing values and drop any remaining NaNs
data = data.fillna(method='ffill').dropna()
 
# Reset the index and rename the 'DATE' column to 'Year'
data = data.reset_index()
data.rename(columns={'DATE': 'Year'}, inplace=True)
 
# Ensure 'Year' is in datetime format
data['Year'] = pd.to_datetime(data['Year'])
 
# Calculate GDP growth rate
data['GDP_Growth'] = data['GDP'].pct_change() * 100
 
# Calculate growth rates for components
components = ['Consumption', 'Investment', 'Govt_Spending', 'Exports', 'Imports']
for comp in components:
    data[f'{comp}_Growth'] = data[comp].pct_change() * 100
 
# Calculate weights (component shares in GDP)
for comp in components:
    data[f'{comp}_Weight'] = data[comp] / data['GDP']
 
# Calculate contributions to GDP growth
for comp in components:
    data[f'{comp}_Contribution'] = data[f'{comp}_Weight'] * data[f'{comp}_Growth']
 
# Calculate Net Exports contribution
data['Net_Exports'] = data['Exports'] - data['Imports']
data['Net_Exports_Weight'] = data['Net_Exports'] / data['GDP']
data['Net_Exports_Contribution'] = data['Net_Exports_Weight'] * (data['Exports_Growth'] - data['Imports_Growth'])
 
# Define the contributions for visualization
contributions = ['Consumption_Contribution', 'Investment_Contribution', 'Govt_Spending_Contribution', 'Net_Exports_Contribution']
 
# Drop rows with NaN contributions
plot_data = data.dropna(subset=contributions + ['GDP_Growth'])
 
# Melt the data for stacked bar chart
melted_data = plot_data.melt(
    id_vars='Year',
    value_vars=contributions,
    var_name='Component',
    value_name='Contribution'
)
 
# Create a bar plot for contributions
fig = px.bar(
    melted_data,
    x='Year', y='Contribution', color='Component',
    title='Contribuciones al Crecimiento del PIB de E.E.U.U',
    labels={'Year': 'Años', 'Contribution': 'Contribución (%)'},
    barmode='stack'
)
 
# Add GDP Growth as a line plot on the same y-axis
fig.add_scatter(
    x=plot_data['Year'],
    y=plot_data['GDP_Growth'],
    mode='lines+markers',
    name='GDP Growth',
    line=dict(color='black')
)
 
# Update layout to ensure proper percentage formatting
fig.update_layout(
    yaxis=dict(
        title='Contribution (%)',
        tickformat='.1f'  # Format y-axis with one decimal place
    ),
    showlegend=True
)
 
# Show the plot
fig.show()
 
# Print the last few rows of the DataFrame
print(data.tail())
 
 