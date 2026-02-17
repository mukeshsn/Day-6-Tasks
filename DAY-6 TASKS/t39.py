class Shipment:
    def delivery_time(self, distance):
        raise NotImplementedError

class AirShipment(Shipment):
    def delivery_time(self, distance):
        return distance / 800

class GroundShipment(Shipment):
    def delivery_time(self, distance):
        return distance / 60
