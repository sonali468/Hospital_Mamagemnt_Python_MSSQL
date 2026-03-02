class Appointment:

    def __init__(self, appointment_id=0, patient_id=0, doctor_id=0, appointment_date=None, status="SCHEDULED"):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.appointment_date = appointment_date #or datetime.now()
        self.status = status
    
    def __str__(self):
        return f"Appointment[Appointment_id= {self.appointment_id}, Patient_id={self.patient_id}, Doctor_id={self.doctor_id}, Appointment Date={str(self.appointment_date)}, Status={self.status}]"

