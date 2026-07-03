import pytest

from src.binomial_tree import BinomialTreePricer
from src.black_scholes import BlackScholesPricer
from src.option import EuropeanOption


def test_european_tree_converges_to_black_scholes() -> None:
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
    tree_price = BinomialTreePricer(option, steps=1000).price()

    assert tree_price == pytest.approx(bs_price, abs=0.01)


def test_american_put_is_not_cheaper_than_european_put() -> None:
    option = EuropeanOption(
        spot=100,
        strike=100,
        maturity=1,
        risk_free_rate=0.05,
        volatility=0.20,
        option_type="put",
        dividend_yield=0.0,
    )

    european = BinomialTreePricer(
        option, steps=500, american=False
    ).price()
    american = BinomialTreePricer(
        option, steps=500, american=True
    ).price()

    assert american >= european
