# Financial Trading Simulation Performance Comparison

A project comparing the computational performance of financial trading simulations across C++, Python, and Julia.

## Implementation Details

1. **Monte Carlo Option Pricing**
   - Uses Black-Scholes model
   - European call option pricing calculation

2. **Portfolio Optimization Calculation**
   - Optimization based on Markowitz theory
   - Risk-return optimization

3. **Time Series Moving Average Calculation**
   - Moving average calculation on large datasets

## How to Run

### C++
```bash
cd cpp
make
./financial_simulation
```

### Python
```bash
cd python
pip install -r requirements.txt
python financial_simulation.py
```

### Julia
```bash
cd julia
julia financial_simulation.jl
```

## Results

### Performance Comparison Summary

![Benchmark Results](benchmark_comparison_results.png)

Our benchmark tests show significant performance differences across languages and optimization levels:

| Task                       | C++ (Optimized) | Python (Optimized) | Julia (Optimized) | Winner    |
| -------------------------- | --------------- | ------------------ | ----------------- | --------- |
| Monte Carlo Option Pricing | 3.00ms          | 9.68ms             | 4.51ms            | **C++**   |
| Portfolio Optimization     | 6.58ms          | 3.27ms             | 2.16ms            | **Julia** |
| Moving Average Calculation | 20.00ms         | 1706.55ms          | 8.21ms            | **Julia** |

### Key Insights

- **C++** excels in Monte Carlo simulations with manual optimization
- **Julia** provides the best overall performance across different tasks
- **Python** shows dramatic improvements with NumPy vectorization (up to 3,689x speedup)
- Optimization techniques can yield significant performance gains, especially for Python

For detailed analysis and methodology, see [EVALUATION_RESULTS.md](EVALUATION_RESULTS.md).

### Running Benchmarks

To reproduce these results:

```bash
# Run basic benchmark comparison
python run_benchmark.py

# Run basic vs optimized comparison
python run_benchmark_comparison.py
``` 