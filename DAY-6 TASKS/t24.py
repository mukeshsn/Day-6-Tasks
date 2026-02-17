class Workout:
    def calories_burned(self):
        raise NotImplementedError

class Running(Workout):
    def calories_burned(self):
        return 300

class Cycling(Workout):
    def calories_burned(self):
        return 250

class FitnessTracker:
    def track(self, workout: Workout):
        print("Calories:", workout.calories_burned())
