#Tarea del 4 de abril del 25
import pandas as pd
from yahooquery import Ticker
from tabulate import tabulate


 
tickers = ["TSLA", "MSFT", "V", "WBA"]


def get_profitability_ratios(ticker_symbol):
    ticker = Ticker(ticker_symbol)
 
    # Fetch financial data
    income_stmt = ticker.income_statement(frequency='annual').reset_index()
    balance_sheet = ticker.balance_sheet(frequency='annual').reset_index()
 
    # Print column names for debugging
    #print("Income Statement Columns:", income_stmt.columns)
    #print("Balance Sheet Columns:", balance_sheet.columns)
 
    # Ensure ticker symbol exists in data
    if ticker_symbol not in income_stmt['symbol'].values or ticker_symbol not in balance_sheet['symbol'].values:
        print("Error: Financial data not available for", ticker_symbol)
        return pd.DataFrame()
 
    # Extract latest available values safely
    try:
        latest_income_stmt = income_stmt[income_stmt['symbol'] == ticker_symbol].sort_values(by='asOfDate', ascending=False).iloc[0].fillna(0)
        latest_balance_sheet = balance_sheet[balance_sheet['symbol'] == ticker_symbol].sort_values(by='asOfDate', ascending=False).iloc[0].fillna(0)
 
        # Verify column names exist
        columns_needed = ['TotalRevenue', 'GrossProfit', 'OperatingIncome', 'NetIncome', 'TotalAssets', 'OrdinarySharesNumber']
        missing_columns = [col for col in columns_needed if col not in latest_income_stmt and col not in latest_balance_sheet]
        if missing_columns:
            print("Missing columns:", missing_columns)
            return pd.DataFrame()
 
        revenue = latest_income_stmt.get('TotalRevenue', 0)
        gross_profit = latest_income_stmt.get('GrossProfit', 0)
        operating_income = latest_income_stmt.get('OperatingIncome', 0)
        net_income = latest_income_stmt.get('NetIncome', 0)
        total_assets = latest_balance_sheet.get('TotalAssets', 0)
        total_equity = latest_balance_sheet.get('OrdinarySharesNumber', 0)
 
        # Calculate ratios
        ratios = {
            "Gross Profit Margin (%)": round((gross_profit / revenue) * 100, 2) if revenue else 0,
            "Operating Profit Margin (%)": round((operating_income / revenue) * 100, 2) if revenue else 0,
            "Net Profit Margin (%)": round((net_income / revenue) * 100, 2) if revenue else 0,
            "Return on Assets (ROA) (%)": round((net_income / total_assets) * 100, 2) if total_assets else 0,
            "Return on Equity (ROE) (%)": round((net_income / total_equity) * 100, 2) if total_equity else 0,
        }
 
        # Convert to DataFrame
        df = pd.DataFrame(list(ratios.items()), columns=["Metric", "Value"])
 
        # Print formatted table
        print(f"\n📊 Profitability Ratios for {ticker_symbol}:")
        print(tabulate(df, headers='keys', tablefmt='pretty', showindex=False))
 
        return df
    except Exception as e:
        print("Error:", str(e))
        return pd.DataFrame()
    

tickers = ["TSLA", "MSFT", "V", "WBA"]

print("Rentabilidad de Tesla:")
print(get_profitability_ratios("TSLA"))
print("\n")

print("Rentabilidad de Microsoft:")
print(get_profitability_ratios("MSFT"))
print("\n")

print("Rentabilidad de Visa")
print(get_profitability_ratios("V"))
print("\n")

print("Rentabilidad de Walgreens")
print(get_profitability_ratios("WBA"))