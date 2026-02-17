from datetime import datetime

class Task:
    def __init__(self, name):
        self.name = name
        self.completed_time = None

    def complete(self):
        self.completed_time = datetime.now()
