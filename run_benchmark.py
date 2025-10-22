#!/usr/bin/env python3
"""
Financial Simulation Benchmark Execution Script
Compares execution times of C++, Python, and Julia
"""

import subprocess
import time
import re
import matplotlib.pyplot as plt
import numpy as np

def run_cpp_benchmark():
    """Run C++ benchmark"""
    print("Running C++ benchmark...")
    try:
        # Compile and run C++
        subprocess.run(["make", "-C", "cpp"], check=True)
        result = subprocess.run(["./cpp/financial_simulation"], 
                              capture_output=True, text=True, check=True)
        
        # Parse results
        output = result.stdout
        times = {}
        
        # Extract Monte Carlo execution time
        monte_match = re.search(r'Execution time: (\d+) ms', output)
        if monte_match:
            times['monte_carlo'] = int(monte_match.group(1))
        
        # Extract portfolio optimization time
        portfolio_match = re.search(r'Portfolio Optimization.*?Execution time: ([\d.]+) μs \(([\d.]+) ms\)', output, re.DOTALL)
        if portfolio_match:
            times['portfolio'] = float(portfolio_match.group(2))  # Get millisecond value
        else:
            # Try legacy millisecond format
            portfolio_match = re.search(r'Portfolio Optimization.*?Execution time: (\d+) ms', output, re.DOTALL)
            if portfolio_match:
                times['portfolio'] = int(portfolio_match.group(1))
        
        # Extract moving average time
        ma_match = re.search(r'Moving Average Calculation.*?Execution time: (\d+) ms', output, re.DOTALL)
        if ma_match:
            times['moving_average'] = int(ma_match.group(1))
        
        return times
    except Exception as e:
        print(f"C++ execution error: {e}")
        return {}

def run_python_benchmark():
    """Run Python benchmark"""
    print("Running Python benchmark...")
    try:
        result = subprocess.run(["python3", "python/financial_simulation.py"], 
                              capture_output=True, text=True, check=True)
        
        # Parse results
        output = result.stdout
        times = {}
        
        # Extract Monte Carlo execution time
        monte_match = re.search(r'Execution time: ([\d.]+) ms', output)
        if monte_match:
            times['monte_carlo'] = float(monte_match.group(1))
        
        # Extract portfolio optimization time
        portfolio_match = re.search(r'Portfolio Optimization.*?Execution time: ([\d.]+) ms', output, re.DOTALL)
        if portfolio_match:
            times['portfolio'] = float(portfolio_match.group(1))
        
        # Extract moving average time
        ma_match = re.search(r'Moving Average Calculation.*?Execution time: ([\d.]+) ms', output, re.DOTALL)
        if ma_match:
            times['moving_average'] = float(ma_match.group(1))
        
        return times
    except Exception as e:
        print(f"Python execution error: {e}")
        return {}

def run_julia_benchmark():
    """Run Julia benchmark"""
    print("Running Julia benchmark...")
    try:
        result = subprocess.run(["julia", "julia/financial_simulation.jl"], 
                              capture_output=True, text=True, check=True)
        
        # Parse results
        output = result.stdout
        times = {}
        
        # Extract Monte Carlo execution time
        monte_match = re.search(r'Execution time: ([\d.]+) ms', output)
        if monte_match:
            times['monte_carlo'] = float(monte_match.group(1))
        
        # Extract portfolio optimization time
        portfolio_match = re.search(r'Portfolio Optimization.*?Execution time: ([\d.]+) ms', output, re.DOTALL)
        if portfolio_match:
            times['portfolio'] = float(portfolio_match.group(1))
        
        # Extract moving average time
        ma_match = re.search(r'Moving Average Calculation.*?Execution time: ([\d.]+) ms', output, re.DOTALL)
        if ma_match:
            times['moving_average'] = float(ma_match.group(1))
        
        return times
    except Exception as e:
        print(f"Julia execution error: {e}")
        return {}

def plot_results(results):
    """Visualize results in graphs"""
    languages = ['C++', 'Python', 'Julia']
    tasks = ['monte_carlo', 'portfolio', 'moving_average']
    task_names = ['Monte Carlo', 'Portfolio Optimization', 'Moving Average']
    
    # Language name mapping
    lang_mapping = {'C++': 'cpp', 'Python': 'python', 'Julia': 'julia'}
    
    # Prepare data
    data = {}
    for task in tasks:
        data[task] = []
        for lang in languages:
            lang_key = lang_mapping[lang]  # Convert to correct key
            if lang_key in results and task in results[lang_key]:
                value = results[lang_key][task]
                data[task].append(value)
            else:
                data[task].append(0)
    
    # Create graphs
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    for i, (task, task_name) in enumerate(zip(tasks, task_names)):
        ax = axes[i]
        bars = ax.bar(languages, data[task], color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        ax.set_title(f'{task_name} Execution Time Comparison')
        ax.set_ylabel('Execution Time (ms)')
        ax.set_ylim(0, max(data[task]) * 1.1 if data[task] else 100)
        
        # Display values on top of bars
        for bar, value in zip(bars, data[task]):
            if value > 0:
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                       f'{value:.1f}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('benchmark_results.png', dpi=300, bbox_inches='tight')
    plt.show()

def print_summary(results):
    """Display results summary"""
    print("\n" + "="*60)
    print("Benchmark Results Summary")
    print("="*60)
    
    tasks = ['monte_carlo', 'portfolio', 'moving_average']
    task_names = ['Monte Carlo', 'Portfolio Optimization', 'Moving Average']
    
    for task, task_name in zip(tasks, task_names):
        print(f"\n{task_name}:")
        print("-" * 40)
        
        fastest_time = float('inf')
        fastest_lang = None
        
        for lang in ['cpp', 'python', 'julia']:
            if lang in results and task in results[lang]:
                time_val = results[lang][task]
                print(f"{lang.upper():8}: {time_val:8.2f} ms")
                
                if time_val < fastest_time:
                    fastest_time = time_val
                    fastest_lang = lang
        
        if fastest_lang:
            print(f"Fastest: {fastest_lang.upper()} ({fastest_time:.2f} ms)")

def main():
    """Main execution function"""
    print("Financial Simulation Benchmark Started")
    print("="*50)
    
    results = {}
    
    # Run benchmarks for each language
    results['cpp'] = run_cpp_benchmark()
    results['python'] = run_python_benchmark()
    results['julia'] = run_julia_benchmark()
    
    # Display results
    print_summary(results)
    
    # Create graphs
    try:
        plot_results(results)
        print("\nGraph saved as 'benchmark_results.png'.")
    except Exception as e:
        print(f"Graph creation error: {e}")

if __name__ == "__main__":
    main() 