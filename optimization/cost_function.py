"""
Multi-objective cost function for route optimization.
Combines distance, fuel consumption, CO2 emissions, and delay penalties.

Cost = α × distance + β × fuel + γ × CO2 + δ × delay

TODO:
- Implement cost calculation function
- Add weight normalization
- Support different optimization objectives
- Add constraint handling
"""

# TODO: Define cost function class
# TODO: Implement individual cost components
# TODO: Add weight configuration support

class CostFunction:
    def __init__(self, weights, bounds):
        self.weights = weights
        self.bounds = bounds

    def normalize(self, value, min_v, max_v):
        if max_v == min_v:
            return 0.0
        return (value - min_v) / (max_v - min_v)

    def compute_cost(self, metrics):
        d = self.normalize(metrics["distance"],
                            *self.bounds["distance"])
        f = self.normalize(metrics["fuel"],
                            *self.bounds["fuel"])
        c = self.normalize(metrics["co2"],
                            *self.bounds["co2"])
        t = self.normalize(metrics["delay"],
                            *self.bounds["delay"])

        cost = (
            self.weights["distance"] * d +
            self.weights["fuel"] * f +
            self.weights["co2"] * c +
            self.weights["delay"] * t
        )

        return cost
