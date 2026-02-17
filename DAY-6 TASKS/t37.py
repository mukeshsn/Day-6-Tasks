import statistics

class ConsistencyChecker:
    def __init__(self, results):
        self.results = results

    def consistency(self):
        return statistics.stdev(self.results)
