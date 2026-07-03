import time

from src.binomial_tree import BinomialTreePricer
from src.black_scholes import BlackScholesPricer
from src.monte_carlo import MonteCarloPricer
from src.option import EuropeanOption


def run_comparison() -> None:
    option = EuropeanOption(
        spot=100.0,
        strike=100.0,
        maturity=1.0,
        risk_free_rate=0.05,
        volatility=0.20,
        option_type="call",
        dividend_yield=0.02,
    )

    bs_start = time.perf_counter()
    bs = BlackScholesPricer(option)
    bs_price = bs.price()
    bs_time = time.perf_counter() - bs_start

    tree_start = time.perf_counter()
    tree_price = BinomialTreePricer(option, steps=500).price()
    tree_time = time.perf_counter() - tree_start

    mc_start = time.perf_counter()
    mc_result = MonteCarloPricer(
        option,
        simulations=100_000,
        seed=42,
        antithetic=True,
    ).price()
    mc_time = time.perf_counter() - mc_start

    print("OPTION PRICING MODEL COMPARISON")
    print("-" * 42)
    print(f"Black-Scholes price: {bs_price:.6f}")
    print(f"Binomial price:     {tree_price:.6f}")
    print(f"Monte Carlo price:  {mc_result.price:.6f}")
    print(f"MC standard error:  {mc_result.standard_error:.6f}")
    print(
        "MC 95% interval:   "
        f"({mc_result.confidence_interval_95[0]:.6f}, "
        f"{mc_result.confidence_interval_95[1]:.6f})"
    )
    print()
    print("GREEKS")
    print("-" * 42)
    print(f"Delta: {bs.delta():.6f}")
    print(f"Gamma: {bs.gamma():.6f}")
    print(f"Vega:  {bs.vega():.6f}")
    print(f"Theta: {bs.theta():.6f}")
    print(f"Rho:   {bs.rho():.6f}")
    print()
    print(f"Put-call parity error: {bs.put_call_parity_error():.12f}")
    print()
    print("EXECUTION TIME")
    print("-" * 42)
    print(f"Black-Scholes: {bs_time:.6f} seconds")
    print(f"Binomial tree: {tree_time:.6f} seconds")
    print(f"Monte Carlo:   {mc_time:.6f} seconds")


if __name__ == "__main__":
    run_comparison()
