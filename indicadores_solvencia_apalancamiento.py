#Tarea 27 Indicadores de Solvencia
from yahooquery import Ticker
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from tabulate import tabulate 

def get_financial_ratios(ticker_symbol):
    ticker = Ticker(ticker_symbol)
 
    # Fetch financial data
    income_stmt = ticker.income_statement(frequency='annual').reset_index()
    balance_sheet = ticker.balance_sheet(frequency='annual').reset_index()
 
    # Save income statement and balance sheet to CSV
    income_stmt.to_csv(f"{ticker_symbol}_income_statement.csv", index=False)
    balance_sheet.to_csv(f"{ticker_symbol}_balance_sheet.csv", index=False)
 
    # Ensure necessary columns exist
    required_columns = ['asOfDate', 'TotalRevenue', 'TotalAssets', 'TotalLiabilitiesNetMinorityInterest',
                        'TotalDebt', 'StockholdersEquity', 'EBIT', 'InterestExpense']
 
    if not all(col in income_stmt.columns or col in balance_sheet.columns for col in required_columns):
        print("Required columns are missing.")
        return pd.DataFrame()
 
    # Extract latest available date
    latest_date = balance_sheet['asOfDate'].max()
 
    # Prepare historical leverage ratios
    leverage_ratios_list = []
 
    for _, row in balance_sheet.iterrows():
        date = row['asOfDate']
        total_assets = row.get('TotalAssets', 0)
        total_liabilities = row.get('TotalLiabilitiesNetMinorityInterest', 0)
        total_debt = row.get('TotalDebt', 0)
        shareholders_equity = row.get('StockholdersEquity', 0)
        ebit = income_stmt.loc[income_stmt['asOfDate'] == date, 'EBIT'].values[0] if date in income_stmt['asOfDate'].values else 0
        interest_expense = income_stmt.loc[income_stmt['asOfDate'] == date, 'InterestExpense'].values[0] if date in income_stmt['asOfDate'].values else 0
 
        # Calculate leverage and solvency ratios
        debt_to_assets_ratio = round((total_liabilities / total_assets), 2) if total_assets else 0
        debt_to_equity_ratio = round((total_debt / shareholders_equity), 2) if shareholders_equity else 0
        equity_ratio = round((shareholders_equity / total_assets), 2) if total_assets else 0
        interest_coverage_ratio = round((ebit / interest_expense), 2) if interest_expense else 0
        debt_ratio = round((total_debt / total_assets), 2) if total_assets else 0
 
        leverage_ratios_list.append({
            "asOfDate": date,
            "Debt to Assets Ratio": debt_to_assets_ratio,
            "Debt to Equity Ratio": debt_to_equity_ratio,
            "Equity Ratio": equity_ratio,
            "Interest Coverage Ratio": interest_coverage_ratio,
            "Debt Ratio": debt_ratio
        })
 
    # Convert to DataFrame
    df_leverage = pd.DataFrame(leverage_ratios_list)
 
    # Print formatted tables with latest date in the title
    print(f"\n📊 Leverage (Solvency) Ratios History for {ticker_symbol} (As of {latest_date}):")
    print(tabulate(df_leverage, headers='keys', tablefmt='pretty', showindex=False))
 
    return df_leverage
 
# Example usage
ticker_symbol = "AAPL"  # Replace with any stock ticker
#df_leverage = get_financial_ratios(ticker_symbol)


df_leverage_tesla = get_financial_ratios("TSLA")
print()
df_lever_msft = get_financial_ratios("MSFT")
print()
df_lever_visa = get_financial_ratios("V")
print()
df_lever_wallgrens = get_financial_ratios("WBA")
