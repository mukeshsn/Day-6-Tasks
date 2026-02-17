class Vehicle:
    def start(self):
        raise NotImplementedError
    def stop(self):
        raise NotImplementedError

class Car(Vehicle):
    def start(self):
        print("Car engine started")
    def stop(self):
        print("Car stopped")

class Bike(Vehicle):
    def start(self):
        print("Bike engine started")
    def stop(self):
        print("Bike stopped")
