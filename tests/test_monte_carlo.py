from src.black_scholes import BlackScholesPricer
from src.monte_carlo import MonteCarloPricer
from src.option import EuropeanOption


def test_black_scholes_price_inside_mc_confidence_interval() -> None:
    option = EuropeanOption(
        spot=100,
        strike=100,
        maturity=1,
        risk_free_rate=0.05,
        volatility=0.20,
        option_type="call",
        dividend_yield=0.02,
    )

    bs_price = BlackScholesPricer(option).price()
    result = MonteCarloPricer(
        option,
        simulations=200_000,
        seed=42,
        antithetic=True,
    ).price()

    lower, upper = result.confidence_interval_95
    assert lower <= bs_price <= upper
