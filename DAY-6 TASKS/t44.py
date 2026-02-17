import statistics

class ReportGenerator:
    def __init__(self, data):
        self.data = data

    def summary(self):
        return {
            "mean": statistics.mean(self.data),
            "median": statistics.median(self.data)
        }