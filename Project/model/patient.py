class Patient:

    def __init__(self, patient_id=0, name="", phone="", email="", address=""):
        self.patient_id = patient_id
        self.name = name
        self. phone = phone
        self.email= email
        self.address = address
    
    def __str__(self):
        return f"Patient[ID: {self.patient_id}, Name: {self.name}, Phone: {self.phone}, Email: {self.email}, Address: {self.address}]"
