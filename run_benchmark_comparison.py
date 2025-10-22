#!/usr/bin/env python3
"""
Financial Simulation Benchmark Comparison Script
Compares performance between basic and optimized versions
"""

import subprocess
import re
import time
import os
import matplotlib.pyplot as plt
import numpy as np

def run_cpp_benchmark(version):
    """Run C++ benchmark"""
    print(f"Running C++ benchmark... ({version})")
    
    # Compile and run C++
    cpp_dir = "cpp"
    os.chdir(cpp_dir)
    
    # Compile
    if version == "basic":
        subprocess.run(["make", "basic"], check=True)
        executable = "./financial_simulation_basic"
    else:
        subprocess.run(["make", "optimized"], check=True)
        executable = "./financial_simulation"
    
    # Execute
    result = subprocess.run([executable], 
                          capture_output=True, text=True, check=True)
    
    os.chdir("..")
    
    # Parse results
    output = result.stdout
    
    # Extract Monte Carlo execution time
    monte_carlo_match = re.search(r'Execution time: (\d+) ms', output)
    monte_carlo_time = int(monte_carlo_match.group(1)) if monte_carlo_match else 0
    
    # Extract portfolio optimization time
    portfolio_match = re.search(r'Portfolio Optimization.*?Execution time: ([\d.]+) μs \(([\d.]+) ms\)', output, re.DOTALL)
    if portfolio_match:
        portfolio_time = float(portfolio_match.group(2))
    else:
        portfolio_match = re.search(r'Portfolio Optimization.*?Execution time: (\d+) ms', output, re.DOTALL)
        portfolio_time = int(portfolio_match.group(1)) if portfolio_match else 0
    
    # Extract moving average time
    moving_avg_match = re.search(r'Moving Average Calculation.*?Execution time: (\d+) ms', output, re.DOTALL)
    moving_avg_time = int(moving_avg_match.group(1)) if moving_avg_match else 0
    
    return {
        'monte_carlo': monte_carlo_time,
        'portfolio': portfolio_time,
        'moving_average': moving_avg_time
    }

def run_python_benchmark(version):
    """Run Python benchmark"""
    print(f"Running Python benchmark... ({version})")
    
    # Execute Python
    if version == "basic":
        script = "python/financial_simulation_basic.py"
    else:
        script = "python/financial_simulation.py"
    
    result = subprocess.run(["python3", script], 
                          capture_output=True, text=True, check=True)
    
    # Parse results
    output = result.stdout
    
    # Extract Monte Carlo execution time
    monte_carlo_match = re.search(r'Execution time: ([\d.]+) ms', output)
    monte_carlo_time = float(monte_carlo_match.group(1)) if monte_carlo_match else 0
    
    # Extract portfolio optimization time
    portfolio_match = re.search(r'Portfolio Optimization.*?Execution time: ([\d.]+) ms', output, re.DOTALL)
    portfolio_time = float(portfolio_match.group(1)) if portfolio_match else 0
    
    # Extract moving average time
    moving_avg_match = re.search(r'Moving Average Calculation.*?Execution time: ([\d.]+) ms', output, re.DOTALL)
    moving_avg_time = float(moving_avg_match.group(1)) if moving_avg_match else 0
    
    return {
        'monte_carlo': monte_carlo_time,
        'portfolio': portfolio_time,
        'moving_average': moving_avg_time
    }

def run_julia_benchmark(version):
    """Run Julia benchmark"""
    print(f"Running Julia benchmark... ({version})")
    
    # Execute Julia
    if version == "basic":
        script = "julia/financial_simulation_basic.jl"
    else:
        script = "julia/financial_simulation.jl"
    
    result = subprocess.run(["julia", script], 
                          capture_output=True, text=True, check=True)
    
    # Parse results
    output = result.stdout
    
    # Extract Monte Carlo execution time
    monte_carlo_match = re.search(r'Execution time: ([\d.]+) ms', output)
    monte_carlo_time = float(monte_carlo_match.group(1)) if monte_carlo_match else 0
    
    # Extract portfolio optimization time
    portfolio_match = re.search(r'Portfolio Optimization.*?Execution time: ([\d.]+) ms', output, re.DOTALL)
    portfolio_time = float(portfolio_match.group(1)) if portfolio_match else 0
    
    # Extract moving average time
    moving_avg_match = re.search(r'Moving Average Calculation.*?Execution time: ([\d.]+) ms', output, re.DOTALL)
    moving_avg_time = float(moving_avg_match.group(1)) if moving_avg_time else 0
    
    return {
        'monte_carlo': monte_carlo_time,
        'portfolio': portfolio_time,
        'moving_average': moving_avg_time
    }

def plot_comparison_results(basic_results, optimized_results):
    """Visualize comparison results in graphs"""
    languages = ['C++', 'Python', 'Julia']
    tasks = ['monte_carlo', 'portfolio', 'moving_average']
    task_names = ['Monte Carlo', 'Portfolio Optimization', 'Moving Average']
    
    # Language key mapping
    lang_mapping = {'C++': 'cpp', 'Python': 'python', 'Julia': 'julia'}
    
    # Prepare data
    basic_data = {}
    optimized_data = {}
    
    for task in tasks:
        basic_data[task] = []
        optimized_data[task] = []
        for lang in languages:
            lang_key = lang_mapping[lang]
            basic_data[task].append(basic_results[lang_key][task])
            optimized_data[task].append(optimized_results[lang_key][task])
    
    # Create graphs
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    
    for i, (task, task_name) in enumerate(zip(tasks, task_names)):
        # Basic vs Optimized comparison
        ax1 = axes[0, i]
        x = np.arange(len(languages))
        width = 0.35
        
        bars1 = ax1.bar(x - width/2, basic_data[task], width, label='Basic Version', color='lightcoral', alpha=0.8)
        bars2 = ax1.bar(x + width/2, optimized_data[task], width, label='Optimized Version', color='lightblue', alpha=0.8)
        
        ax1.set_title(f'{task_name} - Basic vs Optimized')
        ax1.set_ylabel('Execution Time (ms)')
        ax1.set_xticks(x)
        ax1.set_xticklabels(languages)
        ax1.legend()
        
        # Display values on top of bars
        for bar, value in zip(bars1, basic_data[task]):
            if value > 0:
                ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                        f'{value:.1f}', ha='center', va='bottom', fontsize=8)
        
        for bar, value in zip(bars2, optimized_data[task]):
            if value > 0:
                ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                        f'{value:.1f}', ha='center', va='bottom', fontsize=8)
        
        # Display speedup ratio
        ax2 = axes[1, i]
        speedup_data = []
        for j, lang in enumerate(languages):
            if basic_data[task][j] > 0 and optimized_data[task][j] > 0:
                speedup = basic_data[task][j] / optimized_data[task][j]
                speedup_data.append(speedup)
            else:
                speedup_data.append(0)
        
        bars3 = ax2.bar(languages, speedup_data, color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        ax2.set_title(f'{task_name} - Speedup Ratio')
        ax2.set_ylabel('Speedup (x)')
        ax2.axhline(y=1, color='red', linestyle='--', alpha=0.7, label='No improvement')
        
        # Display values on top of bars
        for bar, value in zip(bars3, speedup_data):
            if value > 0:
                ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                        f'{value:.2f}x', ha='center', va='bottom', fontsize=10)
        
        ax2.legend()
    
    plt.tight_layout()
    plt.savefig('benchmark_comparison_results.png', dpi=300, bbox_inches='tight')
    plt.show()

def print_comparison_results(basic_results, optimized_results):
    """Display comparison results"""
    print("\n" + "="*80)
    print("Basic vs Optimized Version Performance Comparison Results")
    print("="*80)
    
    tasks = ['monte_carlo', 'portfolio', 'moving_average']
    task_names = ['Monte Carlo', 'Portfolio Optimization', 'Moving Average']
    
    for task, task_name in zip(tasks, task_names):
        print(f"\n{task_name}:")
        print("-" * 60)
        
        for lang in ['cpp', 'python', 'julia']:
            basic_time = basic_results[lang][task]
            optimized_time = optimized_results[lang][task]
            
            if basic_time > 0 and optimized_time > 0:
                speedup = basic_time / optimized_time
                improvement = ((basic_time - optimized_time) / basic_time) * 100
                
                print(f"{lang.upper():8}: {basic_time:8.2f}ms → {optimized_time:8.2f}ms")
                print(f"{'':8}  Speedup: {speedup:.2f}x ({improvement:.1f}% improvement)")
            else:
                print(f"{lang.upper():8}: Measurement failed")

def main():
    print("Financial Simulation Basic vs Optimized Version Benchmark Started")
    print("=" * 70)
    
    # Execute basic version
    print("\n=== Running Basic Version ===")
    basic_results = {}
    basic_results['cpp'] = run_cpp_benchmark("basic")
    basic_results['python'] = run_python_benchmark("basic")
    basic_results['julia'] = run_julia_benchmark("basic")
    
    # Execute optimized version
    print("\n=== Running Optimized Version ===")
    optimized_results = {}
    optimized_results['cpp'] = run_cpp_benchmark("optimized")
    optimized_results['python'] = run_python_benchmark("optimized")
    optimized_results['julia'] = run_julia_benchmark("optimized")
    
    # Display comparison results
    print_comparison_results(basic_results, optimized_results)
    
    # Create graphs
    try:
        plot_comparison_results(basic_results, optimized_results)
        print("\nGraph saved as 'benchmark_comparison_results.png'.")
    except Exception as e:
        print(f"Graph creation error: {e}")
    
    print("\n" + "="*80)
    print("Benchmark Completed")
    print("="*80)

if __name__ == "__main__":
    main() 