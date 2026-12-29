# Family 05 — Probability, Uncertainty & Ensembles (15 methods)

Range: 080–094. Represents, samples, calibrates, monitors, and combines uncertainty and predictive outputs.

| ID | Method | Description |
|---:|---|---|
| 080 | Bayesian Forecasting | Updates prior distributions in light of evidence. |
| 081 | Hamiltonian Monte Carlo / NUTS | Gradient-informed sampling of complex posterior distributions (PyMC, NumPyro, nutpie). |
| 082 | Quantile Regression | Predicts conditional quantiles rather than only a conditional mean. |
| 083 | Conformal Prediction Sets | Constructs prediction sets with coverage guarantees under stated assumptions and supports abstention. |
| 084 | Imprecise Probabilities / Credal Sets | Represents epistemic uncertainty as a set or interval of probabilities. |
| 085 | Dempster-Shafer / Open-World DST | Represents belief and plausibility masses while retaining conflict information. |
| 086 | Bagging | Aggregates models trained on bootstrap/subsampled data to reduce variance. |
| 087 | Boosting | Sequentially combines weak learners to correct predecessor errors. |
| 088 | Stacking | Combines heterogeneous model outputs through a meta-learner. |
| 089 | Bayesian Model Averaging (BMA) | Weights predictions by posterior model probabilities. |
| 090 | Superforecaster Aggregation | Aggregates expert forecasts using measured historical calibration, such as Brier score. |
| 091 | Change-Point Detection (Ruptures / ADWIN) | Detects changes in data-generating regimes or distributions. |
| 092 | CUSUM / EWMA Statistical Process Control | Monitors cumulative or smoothed deviations from a reference process. |
| 093 | Sobol Indices / SALib | Quantifies global input-parameter contributions to output variance. |
| 094 | Lyapunov Exponents / Early-Warning Signals | Studies dynamical instability and candidate early-warning indicators near critical transitions. |

Status: CATALOGED. Coverage guarantees, posterior diagnostics, calibration, and early-warning validity depend on assumptions and data conditions.
