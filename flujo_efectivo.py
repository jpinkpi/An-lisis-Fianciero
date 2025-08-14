#Tarea del 22 de abril 
from yahooquery import Ticker
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
 
# --- SETUP ---
# Choose your ticker symbol
ticker_symbol = "MSFT"
ticker = Ticker(ticker_symbol)
 
# --- FETCH INCOME STATEMENT DATA ---
# Get quarterly income statement
income_stmt = ticker.income_statement(frequency='q')
 
# Prepare and clean revenue data
revenue_df = income_stmt[['asOfDate', 'TotalRevenue']]
revenue_df = revenue_df.dropna().sort_values('asOfDate')
revenue_df['asOfDate'] = pd.to_datetime(revenue_df['asOfDate'])
revenue_df['Quarter_Num'] = range(len(revenue_df))
 
# Convert revenue to millions
revenue_df['Revenue_Millions'] = revenue_df['TotalRevenue'] / 1_000_000
 
# --- TREND LINE CALCULATION ---
# Fit a linear regression to the revenue data
z = np.polyfit(revenue_df['Quarter_Num'], revenue_df['Revenue_Millions'], 1)
p = np.poly1d(z)
slope, intercept = z
 
# Create trend line equation as a string
equation = f"y = {slope:,.2f}x + {intercept:,.2f} (Millions USD)"
 
# Optional: Get the company's full name
try:
    company_name = ticker.summary_detail[ticker_symbol]['longName']
except:
    company_name = ticker_symbol  # fallback if not available
 
# --- PLOTTING ---
plt.figure(figsize=(10, 6))
plt.plot(revenue_df['asOfDate'], revenue_df['Revenue_Millions'], marker='o', label='Quarterly Revenue (Millions)')
plt.plot(revenue_df['asOfDate'], p(revenue_df['Quarter_Num']), 'r--', label='Trend Line')
 
# Add the trend line equation to the plot
plt.text(revenue_df['asOfDate'].iloc[1], revenue_df['Revenue_Millions'].max() * 0.95, equation, color='red', fontsize=12)
 
# Plot settings
plt.title(f'{company_name} Quarterly Revenue Trend (Millions USD)')
plt.xlabel('Quarter')
plt.ylabel('Revenue (Millions USD)')
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# Choose your ticker symbol
ticker_symbol = "TSLA"
ticker = Ticker(ticker_symbol)
 
# --- FETCH INCOME STATEMENT DATA ---
# Get quarterly income statement
income_stmt = ticker.income_statement(frequency='q')
 
# Prepare and clean revenue data
revenue_df = income_stmt[['asOfDate', 'TotalRevenue']]
revenue_df = revenue_df.dropna().sort_values('asOfDate')
revenue_df['asOfDate'] = pd.to_datetime(revenue_df['asOfDate'])
revenue_df['Quarter_Num'] = range(len(revenue_df))
 
# Convert revenue to millions
revenue_df['Revenue_Millions'] = revenue_df['TotalRevenue'] / 1_000_000
 
# --- TREND LINE CALCULATION ---
# Fit a linear regression to the revenue data
z = np.polyfit(revenue_df['Quarter_Num'], revenue_df['Revenue_Millions'], 1)
p = np.poly1d(z)
slope, intercept = z
 
# Create trend line equation as a string
equation = f"y = {slope:,.2f}x + {intercept:,.2f} (Millions USD)"
 
# Optional: Get the company's full name
try:
    company_name = ticker.summary_detail[ticker_symbol]['longName']
except:
    company_name = ticker_symbol  # fallback if not available
 
# --- PLOTTING ---
plt.figure(figsize=(10, 6))
plt.plot(revenue_df['asOfDate'], revenue_df['Revenue_Millions'], marker='o', label='Quarterly Revenue (Millions)')
plt.plot(revenue_df['asOfDate'], p(revenue_df['Quarter_Num']), 'r--', label='Trend Line')
 
# Add the trend line equation to the plot
plt.text(revenue_df['asOfDate'].iloc[1], revenue_df['Revenue_Millions'].max() * 0.95, equation, color='red', fontsize=12)
 
# Plot settings
plt.title(f'{company_name} Quarterly Revenue Trend (Millions USD)')
plt.xlabel('Quarter')
plt.ylabel('Revenue (Millions USD)')
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# Choose your ticker symbol
ticker_symbol = "V"
ticker = Ticker(ticker_symbol)
 
# --- FETCH INCOME STATEMENT DATA ---
# Get quarterly income statement
income_stmt = ticker.income_statement(frequency='q')
 
# Prepare and clean revenue data
revenue_df = income_stmt[['asOfDate', 'TotalRevenue']]
revenue_df = revenue_df.dropna().sort_values('asOfDate')
revenue_df['asOfDate'] = pd.to_datetime(revenue_df['asOfDate'])
revenue_df['Quarter_Num'] = range(len(revenue_df))
 
# Convert revenue to millions
revenue_df['Revenue_Millions'] = revenue_df['TotalRevenue'] / 1_000_000
 
# --- TREND LINE CALCULATION ---
# Fit a linear regression to the revenue data
z = np.polyfit(revenue_df['Quarter_Num'], revenue_df['Revenue_Millions'], 1)
p = np.poly1d(z)
slope, intercept = z
 
# Create trend line equation as a string
equation = f"y = {slope:,.2f}x + {intercept:,.2f} (Millions USD)"
 
# Optional: Get the company's full name
try:
    company_name = ticker.summary_detail[ticker_symbol]['longName']
except:
    company_name = ticker_symbol  # fallback if not available
 
# --- PLOTTING ---
plt.figure(figsize=(10, 6))
plt.plot(revenue_df['asOfDate'], revenue_df['Revenue_Millions'], marker='o', label='Quarterly Revenue (Millions)')
plt.plot(revenue_df['asOfDate'], p(revenue_df['Quarter_Num']), 'r--', label='Trend Line')
 
# Add the trend line equation to the plot
plt.text(revenue_df['asOfDate'].iloc[1], revenue_df['Revenue_Millions'].max() * 0.95, equation, color='red', fontsize=12)
 
# Plot settings
plt.title(f'{company_name} Quarterly Revenue Trend (Millions USD)')
plt.xlabel('Quarter')
plt.ylabel('Revenue (Millions USD)')
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


ticker_symbol = "WBA"
ticker = Ticker(ticker_symbol)
 
# --- FETCH INCOME STATEMENT DATA ---
# Get quarterly income statement
income_stmt = ticker.income_statement(frequency='q')
 
# Prepare and clean revenue data
revenue_df = income_stmt[['asOfDate', 'TotalRevenue']]
revenue_df = revenue_df.dropna().sort_values('asOfDate')
revenue_df['asOfDate'] = pd.to_datetime(revenue_df['asOfDate'])
revenue_df['Quarter_Num'] = range(len(revenue_df))
 
# Convert revenue to millions
revenue_df['Revenue_Millions'] = revenue_df['TotalRevenue'] / 1_000_000
 
# --- TREND LINE CALCULATION ---
# Fit a linear regression to the revenue data
z = np.polyfit(revenue_df['Quarter_Num'], revenue_df['Revenue_Millions'], 1)
p = np.poly1d(z)
slope, intercept = z
 
# Create trend line equation as a string
equation = f"y = {slope:,.2f}x + {intercept:,.2f} (Millions USD)"
 
# Optional: Get the company's full name
try:
    company_name = ticker.summary_detail[ticker_symbol]['longName']
except:
    company_name = ticker_symbol  # fallback if not available
 
# --- PLOTTING ---
plt.figure(figsize=(10, 6))
plt.plot(revenue_df['asOfDate'], revenue_df['Revenue_Millions'], marker='o', label='Quarterly Revenue (Millions)')
plt.plot(revenue_df['asOfDate'], p(revenue_df['Quarter_Num']), 'r--', label='Trend Line')
 
# Add the trend line equation to the plot
plt.text(revenue_df['asOfDate'].iloc[1], revenue_df['Revenue_Millions'].max() * 0.95, equation, color='red', fontsize=12)
 
# Plot settings
plt.title(f'{company_name} Quarterly Revenue Trend (Millions USD)')
plt.xlabel('Quarter')
plt.ylabel('Revenue (Millions USD)')
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()