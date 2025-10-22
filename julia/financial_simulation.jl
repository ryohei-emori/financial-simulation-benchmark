using Random
using Statistics
using LinearAlgebra

# Monte Carlo option pricing calculation
function monte_carlo_option_pricing(num_simulations)
    # Parameter settings
    S0 = 100.0    # Initial stock price
    K = 100.0     # Strike price
    T = 1.0       # Time to maturity
    r = 0.05      # Risk-free rate
    sigma = 0.2   # Volatility
    
    # Generate normal random numbers
    Z = randn(num_simulations)
    
    # Stock price simulation
    ST = S0 * exp.((r - 0.5 * sigma^2) * T .+ sigma * sqrt(T) * Z)
    
    # Payoff calculation
    payoff = max.(ST .- K, 0.0)
    
    # Option price calculation
    option_price = exp(-r * T) * mean(payoff)
    
    return option_price
end

# Portfolio optimization calculation (equal-weight version)
function portfolio_optimization(num_assets, num_periods)
    # Generate return data
    returns = 0.01 .+ 0.02 * randn(num_assets, num_periods)
    
    # Calculate mean returns
    mean_returns = mean(returns, dims=2)[:]
    
    # Calculate covariance matrix
    covariance = cov(returns, dims=2)
    
    # Equal-weight portfolio
    weights = ones(num_assets) / num_assets
    
    return weights
end

# Moving average calculation
function moving_average(data, window_size)
    n = length(data)
    result = zeros(n - window_size + 1)
    
    for i in 1:(n - window_size + 1)
        sum_val = 0.0
        for j in 0:(window_size-1)  # Start from 0, same logic as C++/Python
            sum_val += data[i + j]
        end
        result[i] = sum_val / window_size
    end
    
    return result
end

# Main function
function main()
    println("=== Financial Simulation (Julia Version) ===")
    
    # 1. Monte Carlo option pricing calculation
    println("\n1. Monte Carlo Option Pricing")
    num_simulations = 100000
    
    start_time = time()
    option_price = monte_carlo_option_pricing(num_simulations)
    end_time = time()
    execution_time = (end_time - start_time) * 1000  # Convert to milliseconds
    
    println("Option price: $option_price")
    println("Execution time: $(round(execution_time, digits=2)) ms")
    
    # 2. Portfolio optimization calculation
    println("\n2. Portfolio Optimization")
    num_assets = 200  # Changed to larger size
    num_periods = 1000  # Changed to larger size
    
    start_time = time()
    weights = portfolio_optimization(num_assets, num_periods)
    end_time = time()
    execution_time = (end_time - start_time) * 1000  # Convert to milliseconds
    
    println("Sum of optimal weights: $(sum(weights))")
    println("Execution time: $(round(execution_time, digits=2)) ms")
    
    # 3. Moving average calculation
    println("\n3. Moving Average Calculation")
    data_size = 1000000
    data = randn(data_size)
    window_size = 20
    
    start_time = time()
    ma_result = moving_average(data, window_size)
    end_time = time()
    execution_time = (end_time - start_time) * 1000  # Convert to milliseconds
    
    println("Moving average calculation completed: $(length(ma_result)) data points")
    println("First 5 moving average values: $(ma_result[1:5])")
    println("Execution time: $(round(execution_time, digits=2)) ms")
end

# Execute
main() 