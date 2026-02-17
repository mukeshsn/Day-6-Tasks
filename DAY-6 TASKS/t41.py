class PaymentGateway:
    def process(self, amount):
        raise NotImplementedError

class StripeGateway(PaymentGateway):
    def process(self, amount):
        print(f"Processed {amount} via Stripe")

class PayPalGateway(PaymentGateway):
    def process(self, amount):
        print(f"Processed {amount} via PayPal")

class PaymentProcessor:
    def execute(self, gateway: PaymentGateway, amount):
        gateway.process(amount)
