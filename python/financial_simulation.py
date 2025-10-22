import numpy as np
import time

def monte_carlo_option_pricing(num_simulations):
    """Monte Carlo option pricing calculation (vectorized version)"""
    # Parameter settings
    S0 = 100.0    # Initial stock price
    K = 100.0     # Strike price
    T = 1.0       # Time to maturity
    r = 0.05      # Risk-free rate
    sigma = 0.2   # Volatility
    
    # Vectorized version
    Z = np.random.normal(0, 1, num_simulations)
    
    # Stock price simulation
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
    
    # Payoff calculation
    payoff = np.maximum(ST - K, 0)
    
    # Option price calculation
    option_price = np.exp(-r * T) * np.mean(payoff)
    
    return option_price

def portfolio_optimization(num_assets, num_periods):
    """Portfolio optimization calculation (equal-weight version, vectorized)"""
    # Generate return data
    returns = np.random.normal(0.01, 0.02, (num_assets, num_periods))
    
    # Calculate mean returns (vectorized)
    mean_returns = np.mean(returns, axis=1)
    
    # Calculate covariance matrix (vectorized)
    covariance = np.cov(returns)
    
    # Equal-weight portfolio
    weights = np.ones(num_assets) / num_assets
    
    return weights

def moving_average(data, window_size):
    """Moving average calculation"""
    n = len(data)
    result = np.zeros(n - window_size + 1)
    
    for i in range(n - window_size + 1):
        sum_val = 0.0
        for j in range(window_size):
            sum_val += data[i + j]
        result[i] = sum_val / window_size
    
    return result

def main():
    print("=== Python Financial Simulation Benchmark ===")
    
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
    
    num_assets = 200  # Changed to larger size
    num_periods = 1000  # Changed to larger size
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
    price_data = np.random.normal(0.0, 1.0, data_size)
    
    window_size = 20
    ma_result = moving_average(price_data, window_size)
    
    end_time = time.time()
    execution_time = (end_time - start_time) * 1000
    
    print(f"Data size: {data_size}, Window size: {window_size}")
    print(f"Result size: {len(ma_result)}")
    print(f"Execution time: {execution_time:.2f} ms")

if __name__ == "__main__":
    main() 