import random

class RecommendationEngine:
    def __init__(self, catalog):
        self.catalog = catalog

    def recommend(self):
        return random.choice(self.catalog)
