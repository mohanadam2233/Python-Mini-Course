class Payment:
    
    def process_payment(self, amount):
        raise NotImplementedError("Subclasses must implement this method.")
    
class CreditCard(Payment):
     def process_payment(self, amount):
        return f"Processing credit card payment of ${amount}."
     
class DebitCard(Payment):
    def process_payment(self, amount):
        return f"Processing debit card payment of ${amount}."

class PayPal(Payment):
    def process_payment(self, amount):
        return f"Processing PayPal payment of ${amount}."
    
def make_payment(payment_method, amount):
    print(payment_method.process_payment(amount))


if __name__ == "__main__":
    # Creating different payment method objects.
    credit = CreditCard()
    debit = DebitCard()
    paypal = PayPal()

    # All use the same method name, but each works differently.
    make_payment(credit, 100)
    make_payment(debit, 150)
    make_payment(paypal, 200)
