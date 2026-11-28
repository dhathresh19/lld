from abc import ABC, abstractmethod

class PaymentGateway(ABC):
    @abstractmethod
    def pay(self, order_id: str, amount: float) -> None:
        pass

class PayU(PaymentGateway):
    def pay(self, order_id: str, amount: float) -> None:
        print(f"Payment for order id {order_id} and amount {amount} is processed through PayU")

class RazorPayAPI:
    def make_paymet(self, invoice_id: str, amount: float):
        print(f"Payment for order id {invoice_id} and amount {amount} is processed through RazorPay")

class RazorPayAdaptar(PaymentGateway):
    def __init__(self):
        self.razorpay_api = RazorPayAPI()

    def pay(self, order_id: str, amount: float):
        self.razorpay_api.make_paymet(invoice_id=order_id, amount=amount)

class CheckoutService:
    def __init__(self, payment_gateway: PaymentGateway):
        self.payment_gateway = payment_gateway

    def checkout(self, order_id: str, amount: float) -> None:
        self.payment_gateway.pay(order_id=order_id, amount=amount)


if __name__ == "__main__":
    checkout_service = CheckoutService(RazorPayAdaptar())
    checkout_service.checkout("123ed5", 10000)