import statistics

class PerformanceAnalyzer:
    def __init__(self, scores):
        self.scores = scores

    def average(self):
        return statistics.mean(self.scores)

    def variation(self):
        return statistics.pvariance(self.scores)
