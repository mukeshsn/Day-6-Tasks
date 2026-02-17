class DeliveryMethod:
    def dispatch(self):
        raise NotImplementedError

class GroundDelivery(DeliveryMethod):
    def dispatch(self):
        print("Dispatch via ground")

class AirDelivery(DeliveryMethod):
    def dispatch(self):
        print("Dispatch via air")

class DispatchSystem:
    def process(self, method: DeliveryMethod):
        method.dispatch()
