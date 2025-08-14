#Tarea Análisis fianciero 4.py
import os
import pandas as pd
import plotly.express as px
from fredapi import Fred
import seaborn as sns 
from matplotlib import pyplot as plt

fred = Fred(api_key="445ecfe086d24aae597b70b5e2507e06")
gdp_series = {
    "USA (QoQ Annualized)": "A191RL1Q225SBEA",  # USA (QoQ % Annualized, needs conversion)
    "Canada (GDP Levels)": "NGDPRSAXDCCAQ",  # Canada (GDP levels, not %)
    "Mexico (GDP Levels)": "NGDPRSAXDCMXQ"  # Mexico (GDP levels, not %)
}
 
# Retrieve data
gdp_data = {country: fred.get_series(series_id) for country, series_id in gdp_series.items()}
 
# Convert to DataFrame
df = pd.DataFrame(gdp_data)
df.index = pd.to_datetime(df.index)
df = df.rename_axis("Date").reset_index()
 
# Convert USA's QoQ annualized growth to YoY growth
df["USA (QoQ Raw)"] = ((1 + df["USA (QoQ Annualized)"] / 100) ** (1/4)) - 1  # Convert annualized to raw QoQ growth
 
# Construct a pseudo-GDP index (assuming base 100)
df["USA (GDP Index)"] = 100 * (1 + df["USA (QoQ Raw)"]).cumprod()
 
# Compute USA YoY growth
df["USA (YoY %)"] = (df["USA (GDP Index)"] / df["USA (GDP Index)"].shift(4) - 1) * 100
 
# Drop unnecessary columns
df = df.drop(columns=["USA (QoQ Annualized)", "USA (QoQ Raw)", "USA (GDP Index)"])
 
# Convert Canada & Mexico from levels to YoY % change if needed
if df["Canada (GDP Levels)"].max() > 100 or df["Mexico (GDP Levels)"].max() > 100:  # If values are large, assume GDP levels
    df["Canada (YoY %)"] = df["Canada (GDP Levels)"].pct_change(4) * 100  # Convert to % change YoY
    df["Mexico (YoY %)"] = df["Mexico (GDP Levels)"].pct_change(4) * 100  # Convert to % change YoY
    df = df.drop(columns=["Canada (GDP Levels)", "Mexico (GDP Levels)"])  # Remove raw levels
 
# Filter data from 2020 onward
df = df[df["Date"] >= "2020-01-01"]
 
# Plot
fig = px.line(df, x="Date", y=df.columns[1:], title="Tasa de Creciemnto del PIB (YoY , %)",
              labels={"value": "Crecimiento del PIB (%)", "Date": "Años"},
              line_shape="linear")
 
fig.update_layout(legend_title="Países", template="presentation",
                  title_font=dict(
        family="Times New Roman",      # Fuente del título
        size=24,             # Tamaño de la fuente
        color="black"        # Color de la fuente
    ),
    xaxis_title_font=dict(
        family="Times New Roman",  # Fuente del título del eje X
        size=20,               # Tamaño de la fuente
        color="black"           # Color de la fuente
    ),
    yaxis_title_font=dict(
        family="Times New Roman",  # Fuente del título del eje Y
        size=20,               # Tamaño de la fuente
        color="black"           # Color de la fuente
    ),
    legend_font=dict(
        family="Times New Roman",  # Fuente de la leyenda
        size=16,                   # Tamaño de la fuente
        color="black"                # Color de la fuente
    ),
    font=dict(
        family="Verdana",  # Fuente general para todo el gráfico
        size=12,           # Tamaño general
        color="darkgray"   # Color general del texto
    )
)
 
fig.show()
print(df)


#Correlacion entre el cambio
correlacion_mex = df["Mexico (YoY %)"].corr(df["USA (YoY %)"])
correlacion_Can = df["Canada (YoY %)"].corr(df["USA (YoY %)"])
print()
print(f"El coeficiente correlación de Karl Pearson en el cabmio del PIB de E.E.U.U Y México es de :{correlacion_mex} ")
print(f"El coeficiente correlación de Karl Pearson en el cabmio del PIB de E.E.U.U Y Canadá es de :{correlacion_Can} ")
print()



#Filtrado de fechas posterior a la pandemia
df = df[df["Date"] >= "2021-07-01"]
print(df)
print()


correlacion_mex_post = df["Mexico (YoY %)"].corr(df["USA (YoY %)"])
correlacion_can_post= df["Canada (YoY %)"].corr(df["USA (YoY %)"])
print(f"El coeficiente correlación de Karl Pearson en el cabmio del PIB de E.E.U.U Y México posetrior al pandemia es de :{correlacion_mex_post} ")
print(f"El coeficiente correlación de Karl Pearson en el cabmio del PIB de E.E.U.U Y Canadá posetrior al pandemia es de :{correlacion_can_post} ")

