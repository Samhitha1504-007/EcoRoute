# GreenRoute Streamlit UI

Web-based dashboard for eco-friendly delivery route optimization.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Launch the app
streamlit run streamlit_app.py
```

Opens at `http://localhost:8501`

## Features

- **Interactive Configuration**: Select depot, delivery stops, vehicle parameters
- **Three Routing Strategies**: Baseline (Dijkstra), Greedy, and Genetic Algorithm (GA)
- **Real-time Optimization**: Run complete route optimization with configurable parameters
- **Sustainability Metrics**: CO₂ emissions, fuel consumption, environmental impact
- **Visual Analytics**: Interactive charts and comparison tables
- **Export Options**: CSV and JSON downloads

## Configuration (Sidebar)

| Setting | Range | Default | Notes |
|---------|-------|---------|-------|
| Depot | Any node | - | Starting point |
| Delivery Stops | 2-5 stops | 3 | Min 2 required |
| Vehicle Load | 5-200 kg | 40 | Affects fuel & CO₂ |
| Area Type | urban/highway | urban | Affects speed & delays |
| Hour of Day | 0-23 | 9 | For traffic prediction |
| GA Generations | 50-300 | 100 | More = better but slower |

## Workflow

1. Configure parameters in sidebar
2. Click **▶️ Run Optimization**
3. Wait for completion (~30-60 seconds)
4. Review KPI cards and comparison table
5. Examine charts
6. Download CSV or JSON

## Understanding Results

### KPI Cards
- 🌱 **CO₂ Savings**: Emission reduction vs baseline
- 💰 **Cost Savings**: Cost reduction vs baseline
- 📏 **Distance Reduction**: Route distance improvement
- ⛽ **Fuel Savings**: Fuel consumption reduction
- ⏱️ **Delay Reduction**: Time savings

### Routing Strategies
| Strategy | Description | Speed | Quality |
|----------|-------------|-------|---------|
| Baseline (Dijkstra) | Distance only | Fast | Basic |
| Greedy | Multi-objective | Medium | Good |
| Optimized (GA) | Evolutionary search | Slow | Best |

### Chart Colors
- 🔴 Red: Baseline
- 🟠 Orange: Greedy
- 🟢 Green: Optimized

## Performance

| GA Generations | Time | Use Case |
|----------------|------|----------|
| 50 | ~15-30s | Fast testing |
| 100 | ~30-60s | Balanced |
| 150+ | ~60-90s | Best results |

**Caching**: First run is slower (~45-75s). Subsequent runs use cache (<5s).

## Export Options

- **CSV**: `route_comparison.csv` - Comparison table for spreadsheets
- **JSON**: `route_optimization_results.json` - Full results with config

## Troubleshooting

| Issue | Solution |
|-------|----------|
| App won't start | `pip install streamlit>=1.28.0` |
| "Graph not found" | Run `python main.py` first |
| "Need 2+ stops" | Select at least 2 delivery stops |
| Running slowly | Reduce GA Generations to 50 |
| "No path found" | Try different node combinations |

## Command-line Options

```bash
# Custom port
streamlit run streamlit_app.py --server.port 8000

# Headless mode (servers)
streamlit run streamlit_app.py --server.headless true

# Debug mode
streamlit run streamlit_app.py --logger.level=debug
```

## Architecture

```
streamlit_app.py (702 lines)
├── Caching Layer (@st.cache_resource)
│   ├── load_graph_data() - Road network
│   └── initialize_delay_model() - ML model
├── Helper Functions (formatting, calculations)
├── Visualization Functions (6 chart types)
└── Main UI
    ├── Sidebar configuration
    ├── Optimization execution
    └── Results display & export
```

## Required Files

```
EcoRoute/
├── streamlit_app.py
├── data/raw/osm/bangalore.graphml
├── analytics/baseline_comparison.py
├── prediction/delay_model.py, delay_rules.py
├── optimization/cost_function.py, genetic_algorithm.py
└── config/config.yaml
```
