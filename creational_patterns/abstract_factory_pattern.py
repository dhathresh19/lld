from abc import ABC, abstractmethod

class PaymentGateway(ABC):
    @abstractmethod
    def process_payment(self, amount: float):
        pass

class Invoice(ABC):
    @abstractmethod
    def generate_invoice(self):
        pass

class RegionFactory(ABC):
    @abstractmethod
    def create_payment_gateway(self, gateway: str) -> PaymentGateway:
        pass

    @abstractmethod
    def create_invoice(self) -> Invoice:
        pass

class RazorpayGateway(PaymentGateway):
    def process_payment(self, amount: float):
        print(f"YAY!!! Payment {amount} processed through Razorpay")

class PayUGateway(PaymentGateway):
    def process_payment(self, amount: float):
        print(f"YAY!!! Payment {amount} processed through PayU")

class PayPalGateway(PaymentGateway):
    def process_payment(self, amount: float):
        print(f"YAY!!! Payment {amount}$ processed through PayPal")

class StripeGateway(PaymentGateway):
    def process_payment(self, amount: float):
        print(f"YAY!!! Payment {amount}$ processed through Stripe")

class GSTInvoice(Invoice):
    def generate_invoice(self):
        print("GST Invoice generated")

class USInvoice(Invoice):
    def generate_invoice(self):
        print("US Invoice generated")

class IndiaFactory(RegionFactory):
    def create_payment_gateway(self, gateway: str) -> PaymentGateway:
        if gateway.lower() == "razorpay":
            return RazorpayGateway()
        elif gateway.lower() == "payu":
            return PayUGateway()
        else:
            raise ValueError("Unknown gateway type passed")

    def create_invoice(self) -> Invoice:
        return GSTInvoice()

class USFactory(RegionFactory):
    def create_payment_gateway(self, gateway: str) -> PaymentGateway:
        if gateway.lower() == "paypal":
            return PayPalGateway()
        elif gateway.lower() == "stripe":
            return StripeGateway()
        else:
            raise ValueError("Unknown gateway type passed")
        
    def create_invoice(self) -> Invoice:
        return USInvoice()

class CheckoutService:
    def __init__(self, factory: RegionFactory, gateway: str):
        self.payment_gateway = factory.create_payment_gateway(gateway)
        self.invoice = factory.create_invoice()
        self.gateway = gateway

    def complete_order(self, amount: float) -> None:
        self.payment_gateway.process_payment(amount)
        self.invoice.generate_invoice()


if __name__ == "__main__":
    india_checkout = CheckoutService(IndiaFactory(), "razorpay")
    india_checkout.complete_order(1000.0)
    us_checkout = CheckoutService(USFactory(), "stripe")
    us_checkout.complete_order(300)
