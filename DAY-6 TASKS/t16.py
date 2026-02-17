import random
from datetime import datetime

class TrainingPipeline:
    def __init__(self, data):
        self.data = data

    def shuffle_data(self):
        random.shuffle(self.data)

    def record_time(self):
        return datetime.now()
