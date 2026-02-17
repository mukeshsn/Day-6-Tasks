class PaymentMethod:
    def pay(self, amount):
        raise NotImplementedError

class CardPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {amount} via Card")

class UPIPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {amount} via UPI")

def checkout(payment: PaymentMethod, amount):
    payment.pay(amount)

