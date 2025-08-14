#25 de marzo del 25
import numpy as np
import pandas as pd
from yahooquery import Ticker
from tabulate import tabulate


#Ejemplo aplicado a mis acciones
tickers = ["TSLA", "MSFT", "V", "WBA"]

#TESLA
symbol = ['TSLA']
tsla = Ticker(symbol)
sd_tsla = pd.DataFrame(tsla.summary_detail).T
sd_tsla.to_csv('tsla_.csv', mode='a', index=True, header=True)
sd_tsla.T.dropna()
print(sd_tsla)
sd_tsla.info()
print(sd_tsla[["trailingAnnualDividendYield","trailingAnnualDividendRate"]])


#Microsoft
symbol = ['MSFT']
msft = Ticker(symbol)
sd_msft= pd.DataFrame(msft.summary_detail).T
sd_msft.to_csv('msft_.csv', mode='a', index=True, header=True)
sd_msft.T.dropna()
print(sd_msft)

print(sd_msft[["dividendRate","exDividendDate", "payoutRatio", "fiveYearAvgDividendYield"]])


#Visa
symbol = ['V']
v = Ticker(symbol)
sd_v= pd.DataFrame(v.summary_detail).T
sd_v.to_csv('v_.csv', mode='a', index=True, header=True)
sd_v.T.dropna()
print(sd_v)
print(sd_v[["dividendRate","exDividendDate", "payoutRatio", "fiveYearAvgDividendYield"]])

#Wallgreens
symbol = ['WBA']
wba= Ticker(symbol)
sd_wba= pd.DataFrame(wba.summary_detail).T
sd_wba.to_csv('wba_.csv', mode='a', index=True, header=True)
sd_wba.T.dropna()
print(sd_wba)
print(sd_wba[["dividendRate","exDividendDate", "payoutRatio", "fiveYearAvgDividendYield"]])

print(wba.balance_sheet())

symbol = ['AAPL']
apple= Ticker(symbol)
bs_aapl = apple.balance_sheet()

if 'CurrentAssets' in bs_aapl.columns and 'CurrentLiabilities' in bs_aapl.columns:
    # Calculate and assign the 'Current Ratio' column
    bs_aapl['Current Ratio'] = bs_aapl['CurrentAssets'] / bs_aapl['CurrentLiabilities']
    print(f"\n📈 Current Ratio for {Ticker}:")
    # Print the result to verify with tabulate
    print("\n📊 Balance Sheet with Current Ratio:")
    print(tabulate(bs_aapl[['asOfDate','CurrentAssets', 'CurrentLiabilities', 'Current Ratio']].head(), headers='keys', tablefmt='pretty', showindex=False))
else:
    print("Required columns 'CurrentAssets' or 'CurrentLiabilities' are missing.")


if 'CurrentAssets' in bs_aapl.columns and 'CurrentLiabilities' in bs_aapl.columns and 'CashAndCashEquivalents' in bs_aapl.columns:
    # Calculate and assign the 'Cash Ratio' column
    bs_aapl['Cash Ratio'] = bs_aapl['CashAndCashEquivalents'] / bs_aapl['CurrentLiabilities']
 
    # Print the result to verify with tabulate
    print(f"\n📈 Cash Ratio for {Ticker}:")
    print("\n📊 Balance Sheet with Cash Ratio:")
    print(tabulate(bs_aapl[['asOfDate', 'CurrentAssets', 'CashAndCashEquivalents', 'CurrentLiabilities', 'Cash Ratio']].head(), headers='keys', tablefmt='pretty', showindex=False))
else:
    print("Required columns 'CurrentAssets', 'CurrentLiabilities' or 'CashAndCashEquivalents' are missing.")