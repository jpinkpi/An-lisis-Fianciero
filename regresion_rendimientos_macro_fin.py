#Tarea 14 fianazas 
#Tarea Finazas 9 de marzo del 25.py

#Analice por medio de regresión los impactos sobre el rendimiento
#de las acciones de sus empresas provenientes de las variables Crec.
#del PIB, tasa de interés y de los propios rendimientos rezagados de las mismas entre sí.
# Subir archivo s de Word e ipynb  a TEAMS. 


import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.tsa.api import VAR
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.vector_ar.vecm import coint_johansen, VECM
from statsmodels.stats.stattools import durbin_watson
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.stattools import jarque_bera
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf
from pandas_datareader import data as web
import datetime
from statsmodels.stats.outliers_influence import variance_inflation_factor
 
# Set start and end dates
start_date = datetime.datetime(1990, 1, 1)
end_date = datetime.datetime.now()
 
# Retrieve Macroeconomic Data from FRED
gdp_data = web.DataReader('GDPC1', 'fred', start_date, end_date).resample('ME').ffill().diff().dropna()  # GDP Growth
interest_rate_data = web.DataReader('FEDFUNDS', 'fred', start_date, end_date).resample('ME').ffill().diff().dropna()  # Interest Rate Changes
 
# Retrieve Stock Data from Yahoo Finance
stocks = ["TSLA", "MSFT", "V", "WBA"]
stock_data = yf.download(stocks, start=start_date, end=end_date, progress=False)['Close']
 
# Compute Monthly Returns
returns = stock_data.resample('ME').ffill().pct_change().dropna()
 
# Align All Data into a Single DataFrame
data = pd.DataFrame({
    'TSLA': returns['TSLA'],
    'MSFT': returns['MSFT'],
    'V': returns['V'],
    'WBA': returns['WBA'],
    'GDP_Growth': gdp_data['GDPC1'],
    'Interest_Rate': interest_rate_data['FEDFUNDS']
}).dropna()
 
# Step 1: ADF Test for Stationarity
def check_stationarity(series):
    result = adfuller(series)
    return result[1] < 0.05  # True if stationary
 
# Apply ADF test to each column
stationary_results = {col: check_stationarity(data[col]) for col in data.columns}
 
# Step 2: Variance Inflation Factor (VIF) for Multicollinearity Check
def calculate_vif(df):
    vif_data = pd.DataFrame()
    vif_data["Feature"] = df.columns
    vif_data["VIF"] = [variance_inflation_factor(df.values, i) for i in range(df.shape[1])]
    return vif_data
 
vif_results = calculate_vif(data)
print("\n📌 *Variance Inflation Factor (VIF) Results:*")
print(vif_results)
 
# Step 3: Remove Highly Correlated Variables if VIF > 10
high_vif_cols = vif_results[vif_results["VIF"] > 10]["Feature"].tolist()
if high_vif_cols:
    print(f"\n⚠ High Multicollinearity detected! Dropping columns: {high_vif_cols}")
    data = data.drop(columns=high_vif_cols)
 
# Step 4: Normalize Data to Improve Numerical Stability
data = (data - data.mean()) / data.std()
 
# Step 5: Decide Model Based on Stationarity
if all(stationary_results.values()):
    print("\n✅ *All variables are stationary. Proceeding with VAR model.*")
 
    # Fit VAR Model
    var_model = VAR(data)
    lag_order = var_model.select_order(maxlags=10)
    var_results = var_model.fit(lag_order.aic)
 
    print(var_results.summary())
    print("\nModel stability:", var_results.is_stable())
 
else:
    print("\n⚠ *Some variables are non-stationary. Checking for cointegration...*")
 
    # Step 6: Johansen Test for Cointegration
    johansen_res = coint_johansen(data, det_order=0, k_ar_diff=5)
    if any(johansen_res.lr1 > johansen_res.cvt[:, 1]):  # Compare to 5% critical value
        print("\n✅ *Cointegration detected. Proceeding with VECM model.*")
 
        # Fit VECM Model
        vecm_model = VECM(data, k_ar_diff=5)
        vecm_results = vecm_model.fit()
        print(vecm_results.summary())
 
    else:
        print("\n❌ *No cointegration detected. Differencing data and using VAR.*")
 
        # Difference data
        data_diff = data.diff().dropna()
        var_model = VAR(data_diff)
        lag_order = var_model.select_order(maxlags=10)
        var_results = var_model.fit(lag_order.aic)
 
        print(var_results.summary())
        print("\nModel stability:", var_results.is_stable())
 
# OLS for comparison
X = data.drop(columns=["TSLA"])  # Example: AAPL as dependent variable
X = sm.add_constant(X)
y = data["TSLA"]
ols_model = sm.OLS(y, X).fit()
 
# Step 7: Condition Number Check
cond_number = np.linalg.cond(X)
print(f"\n📌 *Condition Number:* {cond_number:.2e}")
if cond_number > 1000:
    print("⚠ *Warning: High condition number detected! Possible multicollinearity. Consider using Ridge Regression.*")
 
# Step 8: Diagnostic Tests
print("\n📌 *OLS Model Summary*")
print(ols_model.summary())
 
print("\n🔍 *Diagnostics:*")
print(f"Durbin-Watson Test: {durbin_watson(ols_model.resid)}")
_, pval, _, _ = het_breuschpagan(ols_model.resid, X)
print(f"Breusch-Pagan p-value: {pval}")
jb_stat, jb_p, _, _ = jarque_bera(ols_model.resid)
print(f"Jarque-Bera p-value: {jb_p}")
 
# Step 9: Final Model Selection
print("\n📌 *Final Model Selection*")
if all(stationary_results.values()):
    print("✅ *VAR Model Chosen*: All variables are stationary.")
elif any(johansen_res.lr1 > johansen_res.cvt[:, 1]):
    print("✅ *VECM Model Chosen*: Cointegration detected.")
else:
    print("✅ *VAR Model Chosen with Differenced Data*: No cointegration found.")
 
# Step 10: Plot Residuals
residuales = var_results.resid if 'var_results' in locals() else vecm_results.resid


plt.figure(figsize=(12, 6))
plt.plot(residuales, label="Modelos de Residuales")
plt.legend()
plt.title("Residuales del Modelo Selecto")
plt.show()