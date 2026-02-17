class Vehicle:
    def start_engine(self):
        raise NotImplementedError

class Car(Vehicle):
    def start_engine(self):
        print("Car engine ignition")

class Bus(Vehicle):
    def start_engine(self):
        print("Bus engine ignition")
