using Random
using Statistics

# Monte Carlo option pricing calculation (basic version)
function monte_carlo_option_pricing(num_simulations)
    # Parameter settings
    S0 = 100.0    # Initial stock price
    K = 100.0     # Strike price
    T = 1.0       # Time to maturity
    r = 0.05      # Risk-free rate
    sigma = 0.2   # Volatility
    
    # Basic version: manual loop
    sum_payoff = 0.0
    for i in 1:num_simulations
        Z = randn()
        ST = S0 * exp((r - 0.5 * sigma^2) * T + sigma * sqrt(T) * Z)
        payoff = max(ST - K, 0.0)
        sum_payoff += payoff
    end
    
    return exp(-r * T) * sum_payoff / num_simulations
end

# Portfolio optimization calculation (basic version)
function portfolio_optimization(num_assets, num_periods)
    # Generate return data (manual loop)
    returns = zeros(num_assets, num_periods)
    for i in 1:num_assets
        for j in 1:num_periods
            returns[i, j] = 0.01 + 0.02 * randn()
        end
    end
    
    # Calculate mean returns (manual loop)
    mean_returns = zeros(num_assets)
    for i in 1:num_assets
        sum_val = 0.0
        for j in 1:num_periods
            sum_val += returns[i, j]
        end
        mean_returns[i] = sum_val / num_periods
    end
    
    # Calculate covariance matrix (manual loop)
    covariance = zeros(num_assets, num_assets)
    for i in 1:num_assets
        for j in 1:num_assets
            sum_val = 0.0
            for k in 1:num_periods
                sum_val += (returns[i, k] - mean_returns[i]) * (returns[j, k] - mean_returns[j])
            end
            covariance[i, j] = sum_val / (num_periods - 1)
        end
    end
    
    # Equal-weight portfolio
    weights = ones(num_assets) / num_assets
    
    return weights
end

# Moving average calculation (basic version)
function moving_average(data, window_size)
    n = length(data)
    result = zeros(n - window_size + 1)
    
    for i in 1:(n - window_size + 1)
        sum_val = 0.0
        for j in 0:(window_size-1)
            sum_val += data[i + j]
        end
        result[i] = sum_val / window_size
    end
    
    return result
end

# Main function
function main()
    println("=== Financial Simulation (Julia Basic Version) ===")
    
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
    num_assets = 200
    num_periods = 1000
    
    start_time = time()
    weights = portfolio_optimization(num_assets, num_periods)
    end_time = time()
    execution_time = (end_time - start_time) * 1000  # Convert to milliseconds
    
    println("Sum of optimal weights: $(sum(weights))")
    println("Execution time: $(round(execution_time, digits=2)) ms")
    
    # 3. Moving average calculation
    println("\n3. Moving Average Calculation")
    data_size = 1000000
    data = zeros(data_size)
    for i in 1:data_size
        data[i] = randn()
    end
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