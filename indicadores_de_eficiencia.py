#Tarea del 4 de abril del 2025
import pandas as pd
from yahooquery import Ticker
from tabulate import tabulate

#Indicadores de eficiencia

def get_efficiency_ratios(ticker_symbol):
    ticker = Ticker(ticker_symbol)
 
    # Fetch financial data
    income_stmt = ticker.income_statement(frequency='annual').reset_index()
    balance_sheet = ticker.balance_sheet(frequency='annual').reset_index()
 
    # Save income statement and balance sheet to CSV
    income_stmt.to_csv(f"{ticker_symbol}_income_statement.csv", index=False)
    balance_sheet.to_csv(f"{ticker_symbol}_balance_sheet.csv", index=False)
 
    # Ensure necessary columns exist
    required_columns = ['asOfDate', 'TotalRevenue', 'TotalAssets', 'CostOfRevenue', 'Inventory', 'AccountsReceivable', 'TotalLiabilitiesNetMinorityInterest']
    if not all(col in income_stmt.columns or col in balance_sheet.columns for col in required_columns):
        print("Required columns are missing.")
        return pd.DataFrame()
 
    # Prepare historical efficiency ratios
    efficiency_ratios_list = []
    debt_ratios_list = []
    for _, row in balance_sheet.iterrows():
        date = row['asOfDate']
        revenue = income_stmt.loc[income_stmt['asOfDate'] == date, 'TotalRevenue'].values[0] if date in income_stmt['asOfDate'].values else 0
        cost_of_goods_sold = income_stmt.loc[income_stmt['asOfDate'] == date, 'CostOfRevenue'].values[0] if date in income_stmt['asOfDate'].values else 0
        total_assets = row.get('TotalAssets', 0)
        inventory = row.get('Inventory', 0)
        accounts_receivable = row.get('AccountsReceivable', 0)
        total_liabilities = row.get('TotalLiabilitiesNetMinorityInterest', 0)
 
        # Calculate ratios
        asset_turnover_ratio = round((revenue / total_assets), 2) if total_assets else 0
        inventory_turnover_ratio = round((cost_of_goods_sold / inventory), 2) if inventory else 0
        receivables_turnover_ratio = round((revenue / accounts_receivable), 2) if accounts_receivable else 0
 
 
        efficiency_ratios_list.append({"asOfDate": date, "Asset Turnover Ratio": asset_turnover_ratio, "Inventory Turnover Ratio": inventory_turnover_ratio, "Receivables Turnover Ratio": receivables_turnover_ratio})
 
 
    # Convert to DataFrames
    df_efficiency = pd.DataFrame(efficiency_ratios_list)
 
 
    # Print formatted tables
    print(f"\n📊 Efficiency Ratios History for {ticker_symbol}:")
    print(tabulate(df_efficiency, headers='keys', tablefmt='pretty', showindex=False))
 
 
 
    return df_efficiency


print("Radios de eficiencia de Tesla:")
print(get_efficiency_ratios("TSLA"))
print("\n")

print("Radios de eficiencia de Microsoft:")
print(get_efficiency_ratios("MSFT"))
print("\n")

print("Radios de eficiencia de Visa")
print(get_efficiency_ratios("V"))
print("\n")

print("Radios de eficiencia de Walgreens")
print(get_efficiency_ratios("WBA"))
