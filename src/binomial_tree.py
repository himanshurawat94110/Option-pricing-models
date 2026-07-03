import math

from src.option import EuropeanOption


class BinomialTreePricer:
    def __init__(
        self,
        option: EuropeanOption,
        steps: int = 500,
        american: bool = False,
    ) -> None:
        if steps <= 0:
            raise ValueError("Steps must be positive.")
        self.option = option
        self.steps = steps
        self.american = american

    def price(self) -> float:
        o = self.option
        dt = o.maturity / self.steps
        up = math.exp(o.volatility * math.sqrt(dt))
        down = 1.0 / up
        discount = math.exp(-o.risk_free_rate * dt)

        growth = math.exp(
            (o.risk_free_rate - o.dividend_yield) * dt
        )
        probability = (growth - down) / (up - down)

        if not 0.0 <= probability <= 1.0:
            raise ValueError(
                "Invalid risk-neutral probability. Increase the number of steps."
            )

        values = []
        for j in range(self.steps + 1):
            terminal_spot = o.spot * (up**j) * (down ** (self.steps - j))
            values.append(o.payoff(terminal_spot))

        for step in range(self.steps - 1, -1, -1):
            new_values = []
            for j in range(step + 1):
                continuation = discount * (
                    probability * values[j + 1]
                    + (1.0 - probability) * values[j]
                )

                if self.american:
                    node_spot = o.spot * (up**j) * (down ** (step - j))
                    exercise = o.payoff(node_spot)
                    new_values.append(max(continuation, exercise))
                else:
                    new_values.append(continuation)

            values = new_values

        return values[0]
