import numpy as np
import time
import random

def monte_carlo_option_pricing(num_simulations):
    """Monte Carlo option pricing calculation (basic version)"""
    # Parameter settings
    S0 = 100.0    # Initial stock price
    K = 100.0     # Strike price
    T = 1.0       # Time to maturity
    r = 0.05      # Risk-free rate
    sigma = 0.2   # Volatility
    
    # Basic version: manual loop
    sum_payoff = 0.0
    for i in range(num_simulations):
        Z = random.gauss(0, 1)  # 標準ライブラリのrandom
        ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
        payoff = max(ST - K, 0)
        sum_payoff += payoff
    
    return np.exp(-r * T) * sum_payoff / num_simulations

def portfolio_optimization(num_assets, num_periods):
    """Portfolio optimization calculation (basic version)"""
    # Generate return data (manual loop)
    returns = np.zeros((num_assets, num_periods))
    for i in range(num_assets):
        for j in range(num_periods):
            returns[i, j] = 0.01 + 0.02 * random.gauss(0, 1)
    
    # Calculate mean returns (manual loop)
    mean_returns = np.zeros(num_assets)
    for i in range(num_assets):
        sum_val = 0.0
        for j in range(num_periods):
            sum_val += returns[i, j]
        mean_returns[i] = sum_val / num_periods
    
    # Calculate covariance matrix (manual loop)
    covariance = np.zeros((num_assets, num_assets))
    for i in range(num_assets):
        for j in range(num_assets):
            sum_val = 0.0
            for k in range(num_periods):
                sum_val += (returns[i, k] - mean_returns[i]) * (returns[j, k] - mean_returns[j])
            covariance[i, j] = sum_val / (num_periods - 1)
    
    # Equal-weight portfolio
    weights = np.ones(num_assets) / num_assets
    
    return weights

def moving_average(data, window_size):
    """Moving average calculation (basic version)"""
    n = len(data)
    result = np.zeros(n - window_size + 1)
    
    for i in range(n - window_size + 1):
        sum_val = 0.0
        for j in range(window_size):
            sum_val += data[i + j]
        result[i] = sum_val / window_size
    
    return result

def main():
    print("=== Python Financial Simulation Benchmark (Basic Version) ===")
    
    # 1. Monte Carlo option pricing calculation
    print("\n1. Monte Carlo Option Pricing")
    start_time = time.time()
    
    num_simulations = 100000
    option_price = monte_carlo_option_pricing(num_simulations)
    
    end_time = time.time()
    execution_time = (end_time - start_time) * 1000  # Convert to milliseconds
    
    print(f"Number of simulations: {num_simulations}")
    print(f"Option price: {option_price:.4f}")
    print(f"Execution time: {execution_time:.2f} ms")
    
    # 2. Portfolio optimization calculation
    print("\n2. Portfolio Optimization")
    start_time = time.time()
    
    num_assets = 200
    num_periods = 1000
    weights = portfolio_optimization(num_assets, num_periods)
    
    end_time = time.time()
    execution_time = (end_time - start_time) * 1000
    
    print(f"Number of assets: {num_assets}, Number of periods: {num_periods}")
    print(f"Execution time: {execution_time:.2f} ms")
    
    # 3. Moving average calculation
    print("\n3. Moving Average Calculation")
    start_time = time.time()
    
    # Generate large dataset
    data_size = 1000000
    price_data = np.zeros(data_size)
    for i in range(data_size):
        price_data[i] = random.gauss(0, 1)
    
    window_size = 20
    ma_result = moving_average(price_data, window_size)
    
    end_time = time.time()
    execution_time = (end_time - start_time) * 1000
    
    print(f"Data size: {data_size}, Window size: {window_size}")
    print(f"Result size: {len(ma_result)}")
    print(f"Execution time: {execution_time:.2f} ms")

if __name__ == "__main__":
    main() 