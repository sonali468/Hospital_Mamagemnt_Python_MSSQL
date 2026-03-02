class Doctor:

    def __init__(self, doctor_id=0, doctor_name="", specialization="", consultation_fee=0.0):
        self.doctor_id = doctor_id
        self.doctor_name = doctor_name
        self. specialization = specialization
        self.consultation_fee = consultation_fee
    
    def __str__(self):
        return f"Doctor[ID: {self.doctor_id}, Name: {self.doctor_name}, Specialication: {self.specialization}, Consultation Fee: {self.consultation_fee}]"

