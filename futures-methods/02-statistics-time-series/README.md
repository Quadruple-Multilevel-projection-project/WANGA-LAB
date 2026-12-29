# Family 02 — Statistics & Time Series (18 methods)

Range: 026–043. Models temporal observations, trend, seasonality, multivariate dynamics, and time-varying volatility.

| ID | Method | Description |
|---:|---|---|
| 026 | Naïve Forecast | Uses the latest observed value as the next forecast. |
| 027 | Seasonal Naïve | Uses the corresponding value from the previous seasonal cycle. |
| 028 | Simple Moving Average (SMA) | Averages observations in a fixed trailing window. |
| 029 | Simple Exponential Smoothing (SES) | Applies exponentially decaying weights to past observations. |
| 030 | Holt's Linear Trend | Exponential smoothing with level and trend components. |
| 031 | Holt-Winters | Triple exponential smoothing for level, trend, and seasonality. |
| 032 | Autoregressive Model (AR) | Predicts a series from its own lagged values. |
| 033 | Moving Average Model (MA) | Models a series using lagged forecast errors. |
| 034 | ARMA | Combines autoregressive and moving-average components for stationary series. |
| 035 | ARIMA | Extends ARMA with differencing for non-stationary series. |
| 036 | SARIMA | Adds explicit seasonal components to ARIMA. |
| 037 | SARIMAX | Extends SARIMA with exogenous explanatory variables. |
| 038 | Vector Autoregression (VAR) | Models mutual dynamics among multiple time series. |
| 039 | Vector Error-Correction Model (VECM) | Models short-run dynamics and long-run cointegration. |
| 040 | ARCH | Models time-varying conditional variance. |
| 041 | GARCH | Generalizes ARCH for conditional variance and volatility dynamics. |
| 042 | State Space / Kalman Filter | Estimates latent states from noisy observations over time. |
| 043 | STL Decomposition | Separates trend, seasonal, and remainder components. |

Status: CATALOGED. Stationarity, data sufficiency, leakage controls, horizon, and benchmarks must be specified per use case.
