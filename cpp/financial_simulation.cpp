#include <iostream>
#include <vector>
#include <random>
#include <chrono>
#include <cmath>
#include <algorithm>
#include <iomanip>
#include <numeric>

// Monte Carlo option pricing calculation (optimized version)
double monte_carlo_option_pricing(int num_simulations) {
    std::random_device rd;
    std::mt19937 gen(rd());
    std::normal_distribution<double> normal(0.0, 1.0);
    
    // Parameter settings
    const double S0 = 100.0;    // Initial stock price
    const double K = 100.0;     // Strike price
    const double T = 1.0;       // Time to maturity
    const double r = 0.05;      // Risk-free rate
    const double sigma = 0.2;   // Volatility
    
    // Pre-calculation (computed outside loop)
    const double drift = (r - 0.5 * sigma * sigma) * T;
    const double vol = sigma * sqrt(T);
    const double discount = exp(-r * T);
    
    // Memory optimization: compute at once
    double sum_payoff = 0.0;
    
    // Optimization: direct calculation in loop, reduced memory allocation
    for (int i = 0; i < num_simulations; ++i) {
        const double Z = normal(gen);
        const double ST = S0 * exp(drift + vol * Z);
        const double payoff = std::max(ST - K, 0.0);
        sum_payoff += payoff;
    }
    
    return discount * sum_payoff / num_simulations;
}

// Portfolio optimization calculation (equal-weight version, optimized)
std::vector<double> portfolio_optimization(int num_assets, int num_periods) {
    std::random_device rd;
    std::mt19937 gen(rd());
    std::normal_distribution<double> normal(0.0, 1.0);
    
    // Generate return data (optimization: use 1D array)
    std::vector<double> returns_flat(num_assets * num_periods);
    for (int i = 0; i < num_assets * num_periods; ++i) {
        returns_flat[i] = 0.01 + 0.02 * normal(gen);
    }
    
    // Calculate mean returns (optimization: improved cache efficiency)
    std::vector<double> mean_returns(num_assets);
    for (int i = 0; i < num_assets; ++i) {
        double sum = 0.0;
        for (int j = 0; j < num_periods; ++j) {
            sum += returns_flat[i * num_periods + j];
        }
        mean_returns[i] = sum / num_periods;
    }
    
    // Calculate covariance matrix (optimization: use symmetry, optimize memory access)
    std::vector<std::vector<double>> covariance(num_assets, std::vector<double>(num_assets));
    const double inv_n_minus_1 = 1.0 / (num_periods - 1);
    
    for (int i = 0; i < num_assets; ++i) {
        covariance[i][i] = 0.0; // Initialize diagonal elements
        for (int j = i + 1; j < num_assets; ++j) {
            double sum = 0.0;
            for (int k = 0; k < num_periods; ++k) {
                const double diff_i = returns_flat[i * num_periods + k] - mean_returns[i];
                const double diff_j = returns_flat[j * num_periods + k] - mean_returns[j];
                sum += diff_i * diff_j;
            }
            covariance[i][j] = sum * inv_n_minus_1;
            covariance[j][i] = covariance[i][j]; // Use symmetry
        }
        
        // Calculate diagonal elements
        double sum = 0.0;
        for (int k = 0; k < num_periods; ++k) {
            const double diff = returns_flat[i * num_periods + k] - mean_returns[i];
            sum += diff * diff;
        }
        covariance[i][i] = sum * inv_n_minus_1;
    }
    
    // Equal-weight portfolio
    std::vector<double> weights(num_assets, 1.0 / num_assets);
    
    return weights;
}

// Moving average calculation (optimized version: sliding window)
std::vector<double> moving_average(const std::vector<double>& data, int window_size) {
    const int n = data.size();
    const int result_size = n - window_size + 1;
    std::vector<double> result(result_size);
    
    // Calculate sum of first window
    double window_sum = 0.0;
    for (int i = 0; i < window_size; ++i) {
        window_sum += data[i];
    }
    result[0] = window_sum / window_size;
    
    // Sliding window: calculate new sum from previous sum
    for (int i = 1; i < result_size; ++i) {
        window_sum = window_sum - data[i - 1] + data[i + window_size - 1];
        result[i] = window_sum / window_size;
    }
    
    return result;
}

int main() {
    std::cout << "=== C++ Financial Simulation Benchmark ===" << std::endl;
    
    // 1. Monte Carlo option pricing calculation
    std::cout << "\n1. Monte Carlo Option Pricing" << std::endl;
    auto start = std::chrono::high_resolution_clock::now();
    
    int num_simulations = 100000;
    double option_price = monte_carlo_option_pricing(num_simulations);
    
    auto end = std::chrono::high_resolution_clock::now();
    auto duration = std::chrono::duration_cast<std::chrono::milliseconds>(end - start);
    
    std::cout << "Number of simulations: " << num_simulations << std::endl;
    std::cout << "Option price: " << std::fixed << std::setprecision(4) << option_price << std::endl;
    std::cout << "Execution time: " << duration.count() << " ms" << std::endl;
    
    // 2. Portfolio optimization calculation
    std::cout << "\n2. Portfolio Optimization" << std::endl;
    start = std::chrono::high_resolution_clock::now();
    
    int num_assets = 200;  // Changed to larger size
    int num_periods = 1000;  // Changed to larger size
    std::vector<double> weights = portfolio_optimization(num_assets, num_periods);
    
    end = std::chrono::high_resolution_clock::now();
    auto duration_us = std::chrono::duration_cast<std::chrono::microseconds>(end - start);
    
    std::cout << "Number of assets: " << num_assets << ", Number of periods: " << num_periods << std::endl;
    std::cout << "Execution time: " << duration_us.count() << " μs (" << duration_us.count() / 1000.0 << " ms)" << std::endl;
    
    // 3. Moving average calculation
    std::cout << "\n3. Moving Average Calculation" << std::endl;
    start = std::chrono::high_resolution_clock::now();
    
    // Generate large dataset
    std::vector<double> price_data(1000000);
    std::random_device rd;
    std::mt19937 gen(rd());
    std::normal_distribution<double> normal(0.0, 1.0);
    
    for (int i = 0; i < 1000000; ++i) {
        price_data[i] = normal(gen);
    }
    
    int window_size = 20;
    std::vector<double> ma_result = moving_average(price_data, window_size);
    
    end = std::chrono::high_resolution_clock::now();
    duration = std::chrono::duration_cast<std::chrono::milliseconds>(end - start);
    
    std::cout << "Data size: " << price_data.size() << ", Window size: " << window_size << std::endl;
    std::cout << "Result size: " << ma_result.size() << std::endl;
    std::cout << "Execution time: " << duration.count() << " ms" << std::endl;
    
    return 0;
} 