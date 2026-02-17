import statistics

class StatisticsProcessor:
    def __init__(self, data):
        self.data = data

    def mean(self):
        return statistics.mean(self.data)

    def median(self):
        return statistics.median(self.data)

    def mode(self):
        try:
            return statistics.mode(self.data)
        except:
            return "No unique mode"
