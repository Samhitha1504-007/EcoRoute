# EcoRoute 

**Eco-friendly Delivery Route Optimization System**

## Overview
GreenRoute optimizes delivery routes by minimizing distance, fuel consumption, CO₂ emissions, and delays using a multi-objective cost function and advanced optimization algorithms.

## Architecture

### Project Structure
```
GreenRoute/
├── config/              # Configuration files and constants
├── data/                # Raw and processed datasets
├── prediction/          # ML models for delay and fuel prediction
├── optimization/        # Core route optimization algorithms
├── analytics/           # Performance metrics and reporting
├── utils/               # Shared utilities
├── notebooks/           # Jupyter notebooks for exploration
├── tests/               # Unit tests
├── main.py              # Main entry point
└── requirements.txt     # Python dependencies
```

### Prediction Layer
- **delay_rules.py**: Rule-based delay estimation
- **fuel_rules.py**: Rule-based fuel consumption
- **delay_model.py**: ML delay prediction (LR/RF)
- **fuel_model.py**: ML fuel prediction (optional)
- **feature_engineering.py**: Feature creation and encoding

### Optimization Layer (CORE)
- **cost_function.py**: Multi-objective cost (distance + fuel + CO₂ + delay)
- **greedy_optimizer.py**: Baseline nearest neighbor heuristic
- **genetic_algorithm.py**: Advanced GA optimizer
- **vrp_utils.py**: Distance matrices and VRP utilities

### Analytics Layer
- **baseline_comparison.py**: Compare greedy vs optimized routes
- **emissions_analysis.py**: CO₂ calculations and savings
- **performance_metrics.py**: MAE, RMSE, improvement percentages
- **explainability.py**: Route selection explanations

## Installation

```bash
# Clone repository
git clone <repository-url>
cd GreenRoute

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Run the optimization pipeline
python main.py
```

## Cost Function

The multi-objective cost function is:

**Cost = α × distance + β × fuel + γ × CO₂ + δ × delay**

Weights (α, β, γ, δ) are configurable in `config/config.yaml`

## TODO
- [ ] Implement all modules
- [ ] Train prediction models
- [ ] Integrate optimization algorithms
- [ ] Generate synthetic data
- [ ] Create visualization dashboards
- [ ] Add comprehensive tests

## License
See LICENSE file for details.
Carbon-Aware, Delay-Sensitive Route Optimization for Small-Scale Delivery Fleets Using AI-Driven Decision Models
