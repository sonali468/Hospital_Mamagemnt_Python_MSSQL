from abc import ABC, abstractmethod
from typing import List

from model.appointment import Appointment
from model.patient import Patient
from model.payment import Payment
from model.doctor import Doctor

class ServiceCenterRepository(ABC):

    @abstractmethod
    def add_patient(self, patient: Patient) -> bool:
        pass

    @abstractmethod
    def add_doctor(self, doctor: Doctor) -> bool:
        pass

    @abstractmethod
    def schedule_appointment(self, patient_id:int, doctor_id:int) -> bool:
        pass

    @abstractmethod
    def generate_payment(self, payment: Payment) -> bool:
        pass

    @abstractmethod
    def get_all_payments(self) -> List[Payment]:
        pass

    @abstractmethod
    def update_payment_status(self, payment_id:int, new_status:str) -> bool:
        pass

    @abstractmethod
    def get_patient_appointments(self, patient_id) -> List[Patient]:
        pass
