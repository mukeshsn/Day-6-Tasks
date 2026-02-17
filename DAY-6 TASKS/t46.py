import statistics

class TrainingAnalyzer:
    def __init__(self, scores):
        self.scores = scores

    def average(self):
        return statistics.mean(self.scores)

    def deviation(self):
        return statistics.stdev(self.scores)
