import random
from datetime import datetime

class MLWorkflow:
    def __init__(self, data):
        self.data = data

    def split(self):
        random.shuffle(self.data)
        split_point = int(0.8 * len(self.data))
        train = self.data[:split_point]
        test = self.data[split_point:]
        return train, test

    def record_time(self):
        return datetime.now()
