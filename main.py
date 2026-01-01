"""
GreenRoute - Eco-friendly Delivery Route Optimization
Main entry point for the optimization pipeline.

TODO:
- Load configuration from config.yaml
- Load and preprocess data
- Initialize prediction models
- Run route optimization
- Generate analytics and reports
- Export optimized routes
"""

# TODO: Import necessary modules
# TODO: Load configuration
# TODO: Set up logging
# TODO: Load data from data/processed/
# TODO: Initialize DelayEstimator and FuelEstimator
# TODO: Run optimization (greedy baseline + GA)
# TODO: Compare results
# TODO: Generate reports
# TODO: Save optimized routes
from optimization.dijkstra_baseline import DijkstraBaseline
from utils.osm_loader import road_graph
from utils.graph_builder import load_graphml, base_travel_time
import matplotlib.pyplot as plt
import osmnx as ox
import os

GRAPH_PATH = "data/raw/osm/bangalore.graphml"

def main():
    """
    Main execution function.
    """
    # TODO: Implement main pipeline
    if not os.path.exists(GRAPH_PATH):
        G= road_graph("Bangalore, India", GRAPH_PATH)
    else:
        print("GraphML file already exists. Loading from file.")

    G = load_graphml(GRAPH_PATH) #load graph
    G = base_travel_time(G, speed_kmph=30) #add base travel time

    print("Nodes:", len(G.nodes))
    print("Edges:", len(G.edges))

    print("Visualizing the graph...")
    fig, ax = ox.plot_graph(G, show=False) #to visualise
    plt.show()

if __name__ == "__main__":
    main()
