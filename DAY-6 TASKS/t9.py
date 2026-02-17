import statistics

class DataProcessor:
    def __init__(self, data):
        self.data = data

    def average(self):
        return statistics.mean(self.data)

    def spread(self):
        return statistics.pvariance(self.data)
