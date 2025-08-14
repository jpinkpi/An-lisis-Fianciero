#Tarea  2 de abril
import numpy as np
import pandas as pd
from yahooquery import Ticker
from tabulate import tabulate


tickers = ["TSLA", "MSFT", "V", "WBA"]


symbol = ['TSLA']
tsla = Ticker(symbol)
sd_tsla = pd.DataFrame(tsla.summary_detail).T
sd_tsla.to_csv('tsla_.csv', mode='a', index=True, header=True)
sd_tsla.T.dropna()



symbol = ['MSFT']
msft = Ticker(symbol)
sd_msft= pd.DataFrame(msft.summary_detail).T
sd_msft.to_csv('msft_.csv', mode='a', index=True, header=True)
sd_msft.T.dropna()



#Visa
symbol = ['V']
v = Ticker(symbol)
sd_v= pd.DataFrame(v.summary_detail).T
sd_v.to_csv('v_.csv', mode='a', index=True, header=True)
sd_v.T.dropna()


#Wallgreens
symbol = ['WBA']
wba= Ticker(symbol)
sd_wba= pd.DataFrame(wba.summary_detail).T
sd_wba.to_csv('wba_.csv', mode='a', index=True, header=True)
sd_wba.T.dropna()




print("TSLA")
print(sd_tsla[["volume","averageVolume", "bid", "bidSize", "marketCap","fiftyTwoWeekLow", "regularMarketOpen", "dayHigh"]])


print("MSFT")
print(sd_msft[["volume","averageVolume", "bid", "bidSize", "marketCap", "fiftyDayAverage", "dividendRate", "payoutRatio"]])

print("VISA")
print(sd_v[["volume","averageVolume", "bid", "bidSize", "marketCap", "fiftyDayAverage", "dividendRate", "payoutRatio"]])

print("WBA")
print(sd_wba[["volume","averageVolume", "bid", "bidSize", "marketCap", "fiftyDayAverage", "dividendRate", "payoutRatio"]])



