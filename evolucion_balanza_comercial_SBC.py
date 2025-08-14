#Tarea_7
import pandas as pd
import plotly.graph_objects as go
from fredapi import Fred
import pandas as pd
import plotly.graph_objects as go
from fredapi import Fred

# Configurar API Key de FRED
FRED_API_KEY = '445ecfe086d24aae597b70b5e2507e06'
fred = Fred(api_key=FRED_API_KEY)

# Identificadores de series en FRED
series_ids = {
    'US': 'BOPGSTB',  # Balanza comercial de EE.UU. (Millones USD)
    'Canada': 'XTNTVA01CAM664S',  # Canadá (Millones CAD)
    'Mexico': 'XTNTVA01MXM664S'  # México (Millones MXN)
}

# Obtener datos de la balanza comercial
trade_data = {country: fred.get_series(series_id) for country, series_id in series_ids.items()}
df = pd.DataFrame(trade_data)
df.index = pd.to_datetime(df.index)

# Filtrar datos desde abril de 2009
df = df[df.index >= pd.Timestamp('2009-04-01')]

# Obtener tasas de cambio (USD a CAD, USD a MXN)
exchange_rates = {
    'Canada': 'IR14270',
    'Mexico': 'IR14260'
}

exchange_rate_data = {country: fred.get_series(series_id) for country, series_id in exchange_rates.items()}

# Resampleo y alineación de tasas de cambio
for country, rate_series in exchange_rate_data.items():
    rate_series = rate_series.resample('M').last().interpolate(method='linear')  # Interpolación lineal
    exchange_rate_data[country] = rate_series.reindex(df.index, method='ffill')

# Convertir la balanza comercial a USD
for country, rate_series in exchange_rate_data.items():
    df[country] = df[country].div(rate_series, axis=0)

# Graficar con Plotly
fig = go.Figure()
for country in df.columns:
    fig.add_trace(go.Scatter(x=df.index, y=df[country], mode='lines', name=country))

fig.update_layout(
    title='Balanza Comercial (Convertida a USD)',
    xaxis_title='Fecha',
    yaxis_title='Balanza Comercial (Millones de USD)',
    template='plotly_dark',
    hovermode='x unified'
)

fig.show()
