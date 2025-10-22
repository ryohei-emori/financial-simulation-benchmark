#include <iostream>
#include <vector>
#include <random>
#include <chrono>
#include <cmath>
#include <algorithm>
#include <iomanip>

// Monte Carlo option pricing calculation (basic version)
double monte_carlo_option_pricing(int num_simulations) {
    std::random_device rd;
    std::mt19937 gen(rd());
    std::normal_distribution<double> normal(0.0, 1.0);
    
    // Parameter settings
    double S0 = 100.0;    // Initial stock price
    double K = 100.0;     // Strike price
    double T = 1.0;       // Time to maturity
    double r = 0.05;      // Risk-free rate
    double sigma = 0.2;   // Volatility
    
    // Basic version: simple loop
    double sum_payoff = 0.0;
    
    for (int i = 0; i < num_simulations; ++i) {
        double Z = normal(gen);
        double ST = S0 * exp((r - 0.5 * sigma * sigma) * T + sigma * sqrt(T) * Z);
        double payoff = std::max(ST - K, 0.0);
        sum_payoff += payoff;
    }
    
    return exp(-r * T) * sum_payoff / num_simulations;
}

// Portfolio optimization calculation (basic version)
std::vector<double> portfolio_optimization(int num_assets, int num_periods) {
    std::random_device rd;
    std::mt19937 gen(rd());
    std::normal_distribution<double> normal(0.0, 1.0);
    
    // Generate return data (2D array)
    std::vector<std::vector<double>> returns(num_assets, std::vector<double>(num_periods));
    for (int i = 0; i < num_assets; ++i) {
        for (int j = 0; j < num_periods; ++j) {
            returns[i][j] = 0.01 + 0.02 * normal(gen);
        }
    }
    
    // Calculate mean returns (basic version)
    std::vector<double> mean_returns(num_assets);
    for (int i = 0; i < num_assets; ++i) {
        double sum = 0.0;
        for (int j = 0; j < num_periods; ++j) {
            sum += returns[i][j];
        }
        mean_returns[i] = sum / num_periods;
    }
    
    // Calculate covariance matrix (basic version)
    std::vector<std::vector<double>> covariance(num_assets, std::vector<double>(num_assets));
    for (int i = 0; i < num_assets; ++i) {
        for (int j = 0; j < num_assets; ++j) {
            double sum = 0.0;
            for (int k = 0; k < num_periods; ++k) {
                sum += (returns[i][k] - mean_returns[i]) * (returns[j][k] - mean_returns[j]);
            }
            covariance[i][j] = sum / (num_periods - 1);
        }
    }
    
    // Equal-weight portfolio
    std::vector<double> weights(num_assets, 1.0 / num_assets);
    
    return weights;
}

// Moving average calculation (basic version)
std::vector<double> moving_average(const std::vector<double>& data, int window_size) {
    int n = data.size();
    std::vector<double> result(n - window_size + 1);
    
    for (int i = 0; i <= n - window_size; ++i) {
        double sum = 0.0;
        for (int j = 0; j < window_size; ++j) {
            sum += data[i + j];
        }
        result[i] = sum / window_size;
    }
    
    return result;
}

int main() {
    std::cout << "=== C++ Financial Simulation Benchmark (Basic Version) ===" << std::endl;
    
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
    
    int num_assets = 200;
    int num_periods = 1000;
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