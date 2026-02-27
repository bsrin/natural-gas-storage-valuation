# Natural Gas Storage Pricing Model

## Overview

This project models natural gas price dynamics using seasonal regression and mean-reverting residual behavior. It then evaluates the profitability of a storage contract under operational constraints such as injection limits, withdrawal rates, storage capacity, and holding costs.

The implementation combines time-series modeling with practical contract valuation logic to simulate realistic commodity storage decisions.

------------------------------------------------------------

## Methodology

1) Seasonal Price Modeling

Prices are modeled using a time trend and sinusoidal seasonality:

P(t) = α + βt + a₁cos(2πt/12) + b₁sin(2πt/12)

This captures long-term trend and recurring monthly seasonal effects.

------------------------------------------------------------

2) Mean-Reverting Residual Calibration

Residuals from the seasonal regression are modeled using a discrete approximation of an Ornstein–Uhlenbeck (OU) process to capture short-term mean-reverting behavior.

Estimated parameters:
- κ (speed of mean reversion)
- θ (long-run mean)
- σ (volatility)

------------------------------------------------------------

3) Storage Contract Valuation

The storage engine incorporates:
- Injection rate constraints
- Withdrawal rate constraints
- Maximum storage capacity
- Monthly storage costs
- Inventory tracking

Cash flows are simulated across injection and withdrawal dates to compute total contract value under operational constraints.

------------------------------------------------------------

Project Structure
```
natural-gas-storage-pricing/
│
├── src/
│   ├── seasonal_model.py
│   ├── ou_calibration.py
│   └── storage_contract.py
│
├── data/
│   └── gas_prices.csv
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```
------------------------------------------------------------

How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run:
   python main.py

------------------------------------------------------------

Technologies Used

- Python
- pandas
- numpy
- scikit-learn
- matplotlib

------------------------------------------------------------

This project demonstrates applied time-series modeling, stochastic process approximation, and constraint-based commodity contract valuation in Python.