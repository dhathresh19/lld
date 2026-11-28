class PaymentService:
    def process_payment(self, acct_id: str, amount: float):
        print(f"Payment processed")

class ReservationService:
    def reserve_seats(self, seats: list):
        print(f"Seats reserved")

class NotificationService:
    def send_notification(self, to: str):
        print(f"Notification sent")

class BookingSystem:
    def __init__(self):
        self.payment_service = PaymentService()
        self.reservation_service = ReservationService()
        self.notification_service = NotificationService()

    def book_tickets(self, acct_id: str, amount: float, seats: list, to: str):
        self.payment_service.process_payment(acct_id, amount)
        self.reservation_service.reserve_seats(seats)
        self.notification_service.send_notification(to)


if __name__ == "__main__":
    booking_system = BookingSystem()
    booking_system.book_tickets("a13", 34.0, [1, 2], "absd")