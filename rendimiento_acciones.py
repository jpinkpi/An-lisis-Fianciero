#Tarea análisis financiero
#Tasa de Retorno para mis acciones n

import yfinance as yf
import pandas as pd
import seaborn as sns
from matplotlib import pyplot as plt
from yahooquery import Ticker
import numpy as np 


tickers = ["TSLA", "MSFT", "V", "WBA"]


ticker_general = yf.Tickers(tickers)


    # Obtener el precio actual y datos históricos
info = ticker_general.history(period="2y", interval="1d")
print(info.head().dropna())
#filtrado de información
cierre_ticker = info["Close"]
procentaje_reotnro = cierre_ticker.pct_change()

print("El cierres ajustado de las acciones de mi empresa en los ultimos 5 días es:", )


cierre_ticker_melt= cierre_ticker.reset_index().melt(
    id_vars="Date",
    var_name="Empresa",
    value_name="Precio de Cierre"
)


sns.set(style="darkgrid", context="talk", font="Times New Roman")
sns.lineplot(
    data=cierre_ticker_melt,
    x="Date",
    y="Precio de Cierre",
    hue="Empresa",
    markers="o"
)
plt.title("Precios de Cierre Ajustados (Diarios en 2 años)")
plt.xlabel("Fechas")
plt.ylabel("Precio de cierre (USD)")
plt.grid(True)
plt.show()
