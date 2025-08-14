#Tarea 9 fianazas
#TASA DE DESEMPLEO ZONA T-MEC
import pandas as pd
import pandas_datareader.data as web
import plotly.express as px
 
# Define FRED series IDs for monthly unemployment rates
series_ids = {
    'USA': 'UNRATE',                  # US Unemployment Rate
    'Canada': 'LRHUTTTTCAM156S',      # Canada Unemployment Rate
    'Mexico': 'LRHUTTTTMXM156S'       # Mexico Unemployment Rate
}
 
# Fetch data from FRED
df_list = []
for country, series_id in series_ids.items():
    try:
        df = web.DataReader(series_id, 'fred')
        df.columns = [country]  # Rename column to country name
        df_list.append(df)
    except web.RemoteDataError:
        print(f"Data for {country} with series ID {series_id} could not be retrieved.")
 
# Combine data into a single DataFrame
if df_list:
    data = pd.concat(df_list, axis=1)
 
    # Reset index for easier plotting
    data.reset_index(inplace=True)
 
    # Convert to long format for Plotly
    data_melted = data.melt(id_vars='DATE', var_name='Country', value_name='Unemployment Rate')
 
    # Plot the data using Plotly
    fig = px.line(data_melted, x='DATE', y='Unemployment Rate', color='Country',
                  title='Monthly Unemployment Rates: Canada, Mexico, and USA',
                  labels={'DATE': 'Date', 'Unemployment Rate': 'Rate (%)'},
                  template='plotly_dark')
 
    fig.show()
else:
    print("No data available to plot.")


    import pandas as pd
import plotly.graph_objects as go
from fredapi import Fred
 
# Set up FRED API Key (Replace 'YOUR_API_KEY' with your actual FRED API key)
#FRED_API_KEY = 'YOUR_API_KEY'
fred = Fred(api_key="445ecfe086d24aae597b70b5e2507e06")
 
# Define FRED series IDs for Real Broad Effective Exchange Rate
reer_series = {
    'Canada': 'RBCABIS',#Index 2020=100
    'Mexico': 'RBMXBIS',#Index 2020=100
    'USA': 'RBUSBIS' #Index 2020=100
}
 
# Retrieve REER data
reer_data = {}
for country, series_id in reer_series.items():
    reer_data[country] = fred.get_series(series_id)
 
# Convert to DataFrame
df = pd.DataFrame(reer_data)
df.index = pd.to_datetime(df.index)
 
# Limit the data to start from April 2009
df = df[df.index >= pd.Timestamp('2009-04-01')]
 
# Plot using Plotly
fig = go.Figure()
for country in df.columns:
    fig.add_trace(go.Scatter(x=df.index, y=df[country], mode='lines', name=country))
 
fig.update_layout(
    title='Real Broad Effective Exchange Rate (REER) - USA, Canada, Mexico',
    xaxis_title='Date',
    yaxis_title='Index (Base Year 2020=100)',
    template='plotly_dark'
)
 
fig.show()
 