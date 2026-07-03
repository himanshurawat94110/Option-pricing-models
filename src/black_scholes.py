import math

from scipy.stats import norm

from src.option import EuropeanOption


class BlackScholesPricer:
    def __init__(self, option: EuropeanOption) -> None:
        self.option = option

    def d1(self) -> float:
        o = self.option
        numerator = (
            math.log(o.spot / o.strike)
            + (o.risk_free_rate - o.dividend_yield + 0.5 * o.volatility**2)
            * o.maturity
        )
        denominator = o.volatility * math.sqrt(o.maturity)
        return numerator / denominator

    def d2(self) -> float:
        o = self.option
        return self.d1() - o.volatility * math.sqrt(o.maturity)

    def price(self) -> float:
        o = self.option
        d1 = self.d1()
        d2 = self.d2()

        discounted_spot = o.spot * math.exp(-o.dividend_yield * o.maturity)
        discounted_strike = o.strike * math.exp(
            -o.risk_free_rate * o.maturity
        )

        if o.option_type == "call":
            return (
                discounted_spot * norm.cdf(d1)
                - discounted_strike * norm.cdf(d2)
            )

        return (
            discounted_strike * norm.cdf(-d2)
            - discounted_spot * norm.cdf(-d1)
        )

    def delta(self) -> float:
        o = self.option
        discount = math.exp(-o.dividend_yield * o.maturity)

        if o.option_type == "call":
            return discount * norm.cdf(self.d1())
        return discount * (norm.cdf(self.d1()) - 1.0)

    def gamma(self) -> float:
        o = self.option
        numerator = (
            math.exp(-o.dividend_yield * o.maturity)
            * norm.pdf(self.d1())
        )
        denominator = o.spot * o.volatility * math.sqrt(o.maturity)
        return numerator / denominator

    def vega(self) -> float:
        o = self.option
        return (
            o.spot
            * math.exp(-o.dividend_yield * o.maturity)
            * norm.pdf(self.d1())
            * math.sqrt(o.maturity)
        )

    def theta(self) -> float:
        o = self.option
        d1 = self.d1()
        d2 = self.d2()

        first_term = -(
            o.spot
            * math.exp(-o.dividend_yield * o.maturity)
            * norm.pdf(d1)
            * o.volatility
        ) / (2.0 * math.sqrt(o.maturity))

        if o.option_type == "call":
            second_term = (
                o.dividend_yield
                * o.spot
                * math.exp(-o.dividend_yield * o.maturity)
                * norm.cdf(d1)
            )
            third_term = -(
                o.risk_free_rate
                * o.strike
                * math.exp(-o.risk_free_rate * o.maturity)
                * norm.cdf(d2)
            )
        else:
            second_term = -(
                o.dividend_yield
                * o.spot
                * math.exp(-o.dividend_yield * o.maturity)
                * norm.cdf(-d1)
            )
            third_term = (
                o.risk_free_rate
                * o.strike
                * math.exp(-o.risk_free_rate * o.maturity)
                * norm.cdf(-d2)
            )

        return first_term + second_term + third_term

    def rho(self) -> float:
        o = self.option
        discounted_strike = (
            o.strike
            * o.maturity
            * math.exp(-o.risk_free_rate * o.maturity)
        )

        if o.option_type == "call":
            return discounted_strike * norm.cdf(self.d2())
        return -discounted_strike * norm.cdf(-self.d2())

    def put_call_parity_error(self) -> float:
        o = self.option

        call = EuropeanOption(
            spot=o.spot,
            strike=o.strike,
            maturity=o.maturity,
            risk_free_rate=o.risk_free_rate,
            volatility=o.volatility,
            option_type="call",
            dividend_yield=o.dividend_yield,
        )
        put = EuropeanOption(
            spot=o.spot,
            strike=o.strike,
            maturity=o.maturity,
            risk_free_rate=o.risk_free_rate,
            volatility=o.volatility,
            option_type="put",
            dividend_yield=o.dividend_yield,
        )

        lhs = BlackScholesPricer(call).price() - BlackScholesPricer(put).price()
        rhs = (
            o.spot * math.exp(-o.dividend_yield * o.maturity)
            - o.strike * math.exp(-o.risk_free_rate * o.maturity)
        )
        return lhs - rhs
