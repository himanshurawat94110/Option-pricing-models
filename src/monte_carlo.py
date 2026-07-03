import math
from dataclasses import dataclass

import numpy as np

from src.option import EuropeanOption


@dataclass(frozen=True)
class MonteCarloResult:
    price: float
    standard_error: float
    confidence_interval_95: tuple[float, float]


class MonteCarloPricer:
    def __init__(
        self,
        option: EuropeanOption,
        simulations: int = 100_000,
        seed: int | None = 42,
        antithetic: bool = True,
    ) -> None:
        if simulations <= 1:
            raise ValueError("Simulations must be greater than 1.")

        self.option = option
        self.simulations = simulations
        self.seed = seed
        self.antithetic = antithetic

    def price(self) -> MonteCarloResult:
        o = self.option
        rng = np.random.default_rng(self.seed)

        if self.antithetic:
            half = (self.simulations + 1) // 2
            z_half = rng.standard_normal(half)
            z = np.concatenate([z_half, -z_half])[: self.simulations]
        else:
            z = rng.standard_normal(self.simulations)

        drift = (
            o.risk_free_rate
            - o.dividend_yield
            - 0.5 * o.volatility**2
        ) * o.maturity
        diffusion = o.volatility * math.sqrt(o.maturity) * z

        terminal_spot = o.spot * np.exp(drift + diffusion)

        if o.option_type == "call":
            payoffs = np.maximum(terminal_spot - o.strike, 0.0)
        else:
            payoffs = np.maximum(o.strike - terminal_spot, 0.0)

        discounted_payoffs = (
            math.exp(-o.risk_free_rate * o.maturity) * payoffs
        )

        price = float(np.mean(discounted_payoffs))
        standard_error = float(
            np.std(discounted_payoffs, ddof=1)
            / math.sqrt(self.simulations)
        )

        lower = price - 1.96 * standard_error
        upper = price + 1.96 * standard_error

        return MonteCarloResult(
            price=price,
            standard_error=standard_error,
            confidence_interval_95=(lower, upper),
        )
