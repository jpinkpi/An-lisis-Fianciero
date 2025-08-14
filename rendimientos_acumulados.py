import seaborn as sns
import pandas_datareader as pdr 
from datetime import datetime
import yfinance as yf
import numpy as np
from matplotlib import pyplot as plt 
import pandas as pd
import plotly.express as px
import plotly.io as pio
from fredapi import Fred
import plotly.io as pio
pio.renderers.default = "browser"


tickers = ["TSLA", "MSFT", "V", "WBA"] #Dani aqui en vez estas empresas pones la tuyas y ya,


ticker_general = yf.Tickers(tickers)


    # Obtener el precio actual y datos históricos
info = ticker_general.history(period="2y", interval="1d")
print(info.head().dropna())
#filtrado de información
cierre_ticker = info["Close"]
procentaje_reotnro = cierre_ticker.pct_change() *100

print("El el valor del cierres ajustado de las acciones de las empresas seleccionadas son:", cierre_ticker )
print("La tasa de retorno de las acciones de las empresas sleccionadas en los ultimos 5 días es", procentaje_reotnro)
#Desgloce del valor de la acciones
cierre_ticker_melt= cierre_ticker.reset_index().melt(
    id_vars="Date",
    var_name="Empresa",
    value_name="Precio de Cierre"
)

#Gráfico del valor de las acciones
sns.set(style="darkgrid", context="talk", font="Times New Roman")
sns.lineplot(
    data=cierre_ticker_melt,
    x="Date",
    y="Precio de Cierre",
    hue="Empresa",
    markers="o"
)
plt.title("Precios de cierre ajustados (datos diarios en los últimos 2 años)")
plt.xlabel("Fechas")
plt.ylabel("Precio de cierre (USD)")
plt.grid(True)
plt.show()


#desgloce de la tasa de rendimiento de las acciones
cierre_ticker_melt= procentaje_reotnro.reset_index().melt(
    id_vars="Date",
    var_name="Empresa",
    value_name="Precio de Cierre"
)
#Gráfico de laa tasa de rendimiento de las acciones
sns.set(style="darkgrid", context="talk", font="Times New Roman")
sns.color_palette("Paired")
sns.lineplot(
    data=cierre_ticker_melt,
    x="Date",
    y="Precio de Cierre",
    hue="Empresa",
    markers="o"
)
plt.title("Valor de tasa de retorno de las acciones seleccionadas")
plt.xlabel("Fechas")
plt.ylabel("Porcentaje")
plt.grid(True)
plt.show()


#Utilizando el paquete de datetime, especificamos las fechas em las que nos interesa conseguir
startDate = datetime(2020, 1, 1)  # Fecha de inicio
endDate = datetime.now()   # Fecha de fin

#Derscargamos la informacón para las variables
oil = pdr.DataReader("DCOILWTICO", "fred", startDate, endDate)#Descargamos la información de la siguiente manera con las fechas definidas
gold = pdr.DataReader("IQ12260","fred", startDate, endDate)#repetimos los mismo
gas = pdr.DataReader("DHHNGSP", "fred", startDate, endDate)#repetimos lo mismo


#pegamos los valores obtenidos en uno sola base de datos, esto lo hacemos concatenado los valores un un solo
df= pd.concat([oil, gold, gas], axis=1)#esto signifca que estamos peganodo los valores y axis = 1 signfica que el orden en lo que estmos haciendo es de columna por columna, si axis = 0 signfica que estamos haciendolo fila por fila.

#Como no toda la información está puesta, eliminamos aquellos datos que no tengan registro, esto se hace mediante el metodo dropna
df.dropna(inplace=True)#inplace sinfifica que estamoss actualizando la base de datos para de aquí en adelante dejarla así
#En vez de cógidos confusos cambiamos los nombres de las columnas por nombres  de los bienes
df.columns = ["Oil", "Gold", "Gas"]
print(df)

#ahora cambiamos la informacón por el cambio porcentual de estas
cambio_porcentual = df.pct_change() #los multiplico por cien por amor al arte, o bien puedes dejarlos en decimales
print(cambio_porcentual)

#Graficamos el precio de los recursos
df_melt = df.reset_index().melt(id_vars="DATE", var_name="Recursos", value_name="Valor por unidad en dolar") #"derretimos" los valores de la base de datos para poder manejar bajó nuestro control al gráficacrlo
sns.set(style="darkgrid", context="talk", font="Times New Roman") #Establecemos el estilo de como queremos hacer el gráfico
sns.lineplot(data=df_melt, x="DATE", y="Valor por unidad en dolar", hue="Recursos")# creamos un grafico de líneas con la informacón de los valores derretidos
plt.title("Valor de los recursos por unidad en dólares")
plt.xlabel("Fechas")
plt.ylabel("Precio de Cierre (USD)")
plt.grid(True)
plt.show()

#Graficamos el cambio porcentual
cambio_porcentual_melt = cambio_porcentual.reset_index().melt(id_vars="DATE", var_name="Recursos", value_name="Valor por unidad en dolar")
sns.set(style="darkgrid", context="talk", font="Times New Roman")
sns.lineplot(data=cambio_porcentual_melt, x="DATE", y="Valor por unidad en dolar", hue="Recursos")
plt.title("Cambio porcentual de los recursos")
plt.xlabel("Fechas")
plt.ylabel("Porcentaje de variación")
plt.grid(True)
plt.show()


acciones_y_recursos = pd.concat([cambio_porcentual, procentaje_reotnro], axis=1)
acciones_y_recursos.dropna(inplace=True)
print(acciones_y_recursos)


acciones_y_recursos_melt = acciones_y_recursos.reset_index().melt(id_vars="index", var_name="recursos", value_name="valor por unidad en dolar")
sns.set(style="darkgrid", context="talk", font="Times New Roman")
sns.lineplot(data=acciones_y_recursos_melt, x="index", y="valor por unidad en dolar", hue="recursos", marker="o")
plt.title("Cambio porcentual de los recursos y las acciones")
plt.xlabel("Fechas")
plt.ylabel("Porcentaje de variación")
plt.grid(True)
plt.legend(loc="upper left")
plt.show()


valor_acumulado = (acciones_y_recursos +1).cumprod()
print(valor_acumulado)
valor_acumulado_melt = valor_acumulado.reset_index().melt(id_vars=["index"], var_name="recursos", value_name= "valor")
sns.set(style="darkgrid", context="talk", font="Times New Roman")
sns.lineplot(data=valor_acumulado_melt, x="index", y="valor", hue="recursos", marker="o")
plt.title("Valor Acumulado")
plt.xlabel("Fechas")
plt.ylabel("Porcentaje de variación")
plt.grid(True)
plt.legend(loc="upper left")
plt.show()




#ahora de una sola accion
seleccion = valor_acumulado.drop(columns=["MSFT", "V", "WBA"])
seleccion_melt = seleccion.reset_index().melt(id_vars=["index"], var_name="recursos", value_name="valor")
seleccion_melt["recursos"].astype("category")
sns.set(style="darkgrid", context="talk", font="Times New Roman")
sns.lineplot(data=seleccion_melt, x="index", y="valor", hue="recursos", marker="o")
plt.title("Valor Acumulado")
plt.xlabel("Fechas")
plt.ylabel("Valor en Dólares")
plt.grid(True)
plt.legend(loc="upper left")
plt.show()




print(seleccion)
#Graficando con plotly
import plotly.io as pio
pio.renderers.default = "vscode" 
fig =px.line(valor_acumulado_melt, x="index", y="valor",color="recursos", title="Valor Acumulado")
fig.show()
