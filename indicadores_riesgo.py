'''
#Degree of Operating Leverage (DOL)
 
 
Formula:
 
$$ DOL = \frac{\text{Percentage Change in EBIT}}{\text{Percentage Change in Sales}}$$
 
Explanation:
DOL measures how sensitive a company's operating income (EBIT) is to changes in sales. It reflects the impact of fixed costs in the cost structure. A high DOL means that a small change in sales results in a larger change in EBIT due to high fixed costs.
 
Interpretation:
 
DOL > 1: The company has operating leverage.
 
Higher DOL: More fixed costs, higher risk, and greater potential rewards.
 
Lower DOL: Lower fixed costs, more stability, but limited profit expansion.
 
#Degree of Financial Leverage (DFL)
 
Formula:
 
$$DFL = \frac{\text{Percentage Change in EPS}}{\text{Percentage Change in EBIT}}$$
 
 
Explanation:
DFL measures how sensitive a company's net income (EPS) is to changes in operating income (EBIT) due to the presence of fixed financial costs (interest expenses). Companies with high debt have higher financial leverage.
 
Interpretation:
 
DFL > 1: Indicates financial leverage exists.
 
Higher DFL: More debt financing, higher risk, and greater potential returns for shareholders.
 
Lower DFL: Less debt, lower risk, but limited earnings magnification.
 
#Degree of Combined Leverage (DCL)
 
Formula:
 
$$DCL = \frac{\text{Percentage Change in EPS}}{\text{Percentage Change in Sales}}$$
 
Explanation:
 
DCL combines both operating and financial leverage, showing the total effect of sales changes on EPS. It measures the overall risk exposure from fixed operating and financial costs.
 
Interpretation:
 
Higher DCL: High sensitivity of EPS to sales changes, meaning greater risk and potential for large gains or losses.
 
Lower DCL: More stability, but limited earnings growth.
 
 
#Financial Leverage Ratio (FLR)
 
Formula:
 
$$FLR = \frac{\text{Total Assets}}{\text{Total Equity}}$$
 
 
Explanation:
 
FLR measures the proportion of a company's assets financed by equity versus debt. A higher ratio suggests greater reliance on debt.
 
Interpretation:
 
FLR > 1: The company is using debt financing.
 
Higher FLR: More debt, higher financial risk, but potential for higher returns.
 
Lower FLR: More equity financing, lower risk, but reduced potential for amplified profits.
 
# Beta (β)
 
Formula:
 
$$\beta = \frac{\text{Covariance between Stock Return and Market Return}}{\text{Variance of Market Return}}$$
 
or
 
$$\beta = \frac{\sigma_{i,m}}{\sigma_{m}^2}$$
 
where:
 
$𝜎_{𝑖,𝑚}$  = Covariance of stock and market returns
 
$𝜎_𝑚^2$  = Variance of market return
 
 
Explanation:
 
Beta measures a stock's volatility relative to the market. It indicates how much the stock's price moves in response to market changes.
 
Interpretation:
 
𝛽=1: The stock moves in line with the market.
 
𝛽>1: The stock is more volatile than the market (high risk, high return).
 
𝛽<1: The stock is less volatile than the market (low risk, low return).
 
𝛽<0: The stock moves in the opposite direction of the market (inverse relationship).
 
 
#Summary of Key Insights
 
DOL → Measures operational risk due to fixed costs.
 
DFL → Measures financial risk due to interest costs.
 
DCL → Measures total risk combining operating and financial leverage.
 
FLR → Assesses reliance on debt versus equity.
 
Beta → Evaluates stock market risk.
'''


import pandas as pd
from yahooquery import Ticker
from tabulate import tabulate
 
def get_risk_ratios(ticker_symbol):
    ticker = Ticker(ticker_symbol)
 
    # Fetch financial data
    income_stmt = ticker.income_statement(frequency='annual').reset_index()
    balance_sheet = ticker.balance_sheet(frequency='annual').reset_index()
    summary_detail = ticker.summary_detail
 
    # Convert asOfDate to datetime for consistency
    income_stmt['asOfDate'] = pd.to_datetime(income_stmt['asOfDate'])
    balance_sheet['asOfDate'] = pd.to_datetime(balance_sheet['asOfDate'])
 
    # Save financial data to CSV
    income_stmt.to_csv(f"{ticker_symbol}_income_statement.csv", index=False)
    balance_sheet.to_csv(f"{ticker_symbol}_balance_sheet.csv", index=False)
 
    # Required columns
    required_columns = ['asOfDate', 'TotalRevenue', 'EBIT', 'InterestExpense',
                        'StockholdersEquity', 'TotalAssets']
 
    # Ensure all required columns exist
    missing_cols = [col for col in required_columns if col not in income_stmt.columns and col not in balance_sheet.columns]
    if missing_cols:
        print(f"⚠️ Missing required columns: {missing_cols}")
        return pd.DataFrame()
 
    # Get Beta
    beta = summary_detail.get(ticker_symbol, {}).get('beta', 0)
 
    # Prepare risk ratios list
    risk_ratios_list = []
 
    # Sort income statement by date for DOL calculation
    income_stmt = income_stmt.sort_values(by='asOfDate')
 
    for i in range(1, len(income_stmt)):  # Start from the second row for % change calculations
        prev_row = income_stmt.iloc[i - 1]
        curr_row = income_stmt.iloc[i]
 
        date = curr_row['asOfDate']
        total_revenue = curr_row.get('TotalRevenue', 0)
        prev_total_revenue = prev_row.get('TotalRevenue', 1)  # Avoid division by zero
        ebit = curr_row.get('EBIT', 0)
        prev_ebit = prev_row.get('EBIT', 1)  # Avoid division by zero
        interest_expense = curr_row.get('InterestExpense', 0)
 
        balance_row = balance_sheet[balance_sheet['asOfDate'] == date]
        if balance_row.empty:
            continue
 
        shareholders_equity = balance_row['StockholdersEquity'].values[0] if 'StockholdersEquity' in balance_row else 0
        total_assets = balance_row['TotalAssets'].values[0] if 'TotalAssets' in balance_row else 0
 
        revenue_growth = (total_revenue - prev_total_revenue) / abs(prev_total_revenue) if prev_total_revenue else 0
        ebit_growth = (ebit - prev_ebit) / abs(prev_ebit) if prev_ebit else 0
        dol = round(ebit_growth / revenue_growth, 2) if revenue_growth else 0
        dfl = round(ebit / (ebit - interest_expense), 2) if (ebit - interest_expense) != 0 else 0
        dcl = round(dol * dfl, 2) if dol != 0 and dfl != 0 else 0
        financial_leverage_ratio = round(total_assets / shareholders_equity, 2) if shareholders_equity else 0
 
        # ✅ Check if DOL * DFL ≠ DCL
        if abs(dcl - (dol * dfl)) > 0.01:  # Allowing small floating-point errors
            print(f"⚠️ Inconsistency found on {date}: DOL({dol}) * DFL({dfl}) ≠ DCL({dcl})")
 
        risk_ratios_list.append({
            "asOfDate": date,
            "DOL": dol,
            "DFL": dfl,
            "DCL": dcl,
            "Financial Leverage Ratio": financial_leverage_ratio,
            "Beta": beta
        })
 
    df_risk = pd.DataFrame(risk_ratios_list)
 
    print(f"\n📊 Risk Ratios History for {ticker_symbol}:")
    print(tabulate(df_risk, headers='keys', tablefmt='pretty', showindex=False))
 
    return df_risk
 
# Example usage
df_risk_tsla = get_risk_ratios("TSLA")
df_risk_microsoft = get_risk_ratios("MSFT")
df_risk_visa = get_risk_ratios("V")
df_risk_wba = get_risk_ratios("WBA")
