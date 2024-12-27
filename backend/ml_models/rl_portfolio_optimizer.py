import numpy as np

class PortfolioOptimizer:
    def __init__(self, assets, intiial_allocation):
        self.assets = assets
        self.allocation = np.array(intiial_allocation)
    
    def optimize(self, returns):
        # Example: Proportional rebalancing
        total_return = np.sum(returns)
        self.allocation = (returns / total_return) * 100
        return self.allocation
        