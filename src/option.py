from dataclasses import dataclass


@dataclass(frozen=True)
class EuropeanOption:
    spot: float
    strike: float
    maturity: float
    risk_free_rate: float
    volatility: float
    option_type: str = "call"
    dividend_yield: float = 0.0

    def __post_init__(self) -> None:
        option_type = self.option_type.lower()
        object.__setattr__(self, "option_type", option_type)

        if self.spot <= 0:
            raise ValueError("Spot price must be positive.")
        if self.strike <= 0:
            raise ValueError("Strike price must be positive.")
        if self.maturity <= 0:
            raise ValueError("Maturity must be positive.")
        if self.volatility <= 0:
            raise ValueError("Volatility must be positive.")
        if option_type not in {"call", "put"}:
            raise ValueError("Option type must be 'call' or 'put'.")

    def payoff(self, terminal_spot: float) -> float:
        if self.option_type == "call":
            return max(terminal_spot - self.strike, 0.0)
        return max(self.strike - terminal_spot, 0.0)
