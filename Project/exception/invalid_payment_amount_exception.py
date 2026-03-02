class InvalidPaymentAmountException:

    def __init__(self, message="Invalid payment amount"):
        super().__init__(message)