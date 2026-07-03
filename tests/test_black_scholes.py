import pytest

from src.black_scholes import BlackScholesPricer
from src.option import EuropeanOption


@pytest.fixture
def call_option() -> EuropeanOption:
    return EuropeanOption(
        spot=100,
        strike=100,
        maturity=1,
        risk_free_rate=0.05,
        volatility=0.20,
        option_type="call",
        dividend_yield=0.02,
    )


def test_known_call_price(call_option: EuropeanOption) -> None:
    price = BlackScholesPricer(call_option).price()
    assert price == pytest.approx(9.2270, abs=1e-4)


def test_put_call_parity(call_option: EuropeanOption) -> None:
    error = BlackScholesPricer(call_option).put_call_parity_error()
    assert abs(error) < 1e-10


def test_call_delta_is_positive(call_option: EuropeanOption) -> None:
    delta = BlackScholesPricer(call_option).delta()
    assert 0.0 < delta < 1.0


def test_gamma_is_positive(call_option: EuropeanOption) -> None:
    gamma = BlackScholesPricer(call_option).gamma()
    assert gamma > 0.0


def test_invalid_spot_raises_error() -> None:
    with pytest.raises(ValueError):
        EuropeanOption(
            spot=0,
            strike=100,
            maturity=1,
            risk_free_rate=0.05,
            volatility=0.20,
        )
