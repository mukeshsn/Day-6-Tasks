import random

class Simulation:
    def __init__(self, dataset):
        self.dataset = dataset

    def generate_sample(self, size):
        return random.sample(self.dataset, size)
