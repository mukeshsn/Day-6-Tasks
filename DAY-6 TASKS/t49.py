import random
import statistics

class DataScienceTool:
    def __init__(self, data):
        self.data = data

    def validate_sample(self, size):
        sample = random.sample(self.data, size)
        return {
            "sample": sample,
            "mean": statistics.mean(sample),
            "variance": statistics.pvariance(sample)
        }
