class Payment:

    def __init__(self, payment_id=0, appointment_id=0, payment_date=None, amount=0.0, payment_status="PENDING"):
        self.payment_id = payment_id
        self.appointment_id = appointment_id
        self.payment_date = payment_date
        self.amount = amount
        self.payment_status = payment_status
    
    def __str__(self):
        return f"Payment[Payment ID: {self.payment_id}, Appointment ID: {self.appointment_id}, Payment Date= {str(self.payment_date)}, Amount: {self.amount}, Payment Status= {self.payment_status}]"

