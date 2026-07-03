# Option Pricing Models in Python

This project implements three standard option-pricing approaches:

- Black-Scholes closed-form pricing
- Cox-Ross-Rubinstein binomial trees
- Monte Carlo simulation under geometric Brownian motion

It also includes analytical Greeks, put-call parity checks, American-option
exercise logic, Monte Carlo confidence intervals, and automated tests.

## Project structure

```text
option-pricing-models/
├── src/
│   ├── option.py
│   ├── black_scholes.py
│   ├── binomial_tree.py
│   ├── monte_carlo.py
│   └── analysis.py
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

```bash
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the comparison

From the project root:

```bash
python -m src.analysis
```

## Run tests

```bash
pytest -q
```

## Model assumptions

The Black-Scholes and Monte Carlo implementations assume:

- lognormal stock-price dynamics
- constant volatility
- constant risk-free rate
- continuous dividend yield
- frictionless markets
- no arbitrage
- European exercise, except where the binomial model explicitly enables
  American exercise

## Main outputs

The analysis script displays:

- Black-Scholes price
- binomial-tree price
- Monte Carlo price
- Monte Carlo standard error and 95% confidence interval
- Delta, Gamma, Vega, Theta, and Rho
- put-call parity error
- execution time for each pricing method
