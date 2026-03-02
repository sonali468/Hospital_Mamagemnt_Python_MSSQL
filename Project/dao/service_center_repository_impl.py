import datetime
from typing import List

from dao.service_center_repository import ServiceCenterRepository
from exception.invalid_payment_amount_exception import InvalidPaymentAmountException
from exception.doctor_not_found_exception import DoctorNotFoundException
from exception.patient_not_found_exception import PatientNotFoundException
from exception.invalid_consultation_fee_exception import InvalidConsultationFeeException
from model.doctor import Doctor
from model.patient import Patient
from model.appointment import Appointment
from model.payment import Payment
from util.db_connection import DBConnection

class ServiceCenterRepositoryImpl(ServiceCenterRepository):

    def __init__(self):
        self.conn = DBConnection.get_connection()
        self.cursor = self.conn.cursor()
    

    def add_patient(self, patient) -> bool:
        try:
            self.cursor.execute(
                "insert into Patients(name, phone, email, address) values(%s, %s, %s, %s)",
                (patient.name, patient.phone, patient.email, patient.address)
            )
            self.conn.commit()
            return self.cursor.rowcount > 0
        except Exception as e:
            print("Add patient error: ",e)
            return False
    

    def add_doctor(self, doctor: Doctor) -> bool:
        if doctor.consultation_fee <= 0:
            raise InvalidConsultationFeeException()
        try:
            self.cursor.execute(
                "insert into Doctors(doctor_name, specialization, consultation_fee) values(%s,%s,%s)",
                (doctor.doctor_name, doctor.specialization, doctor.consultation_fee)
            )
            self.conn.commit()
            return self.cursor.rowcount > 0
        except Exception as e:
            print("add doctor error: ",e)
            return False
    

    def get_patient_by_id(self, patient_id:int) -> bool:
        try:
            self.cursor.execute(
                "select * from Patients where patient_id=%s", (patient_id,)
            )
            row = self.cursor.fetchone()
            if row:
                return True
        except Exception as e:
            print("Get patient: ",e)
            return False

    def get_doctor_by_id(self, doctor_id:int) -> bool:
        try:
            self.cursor.execute(
                "select * from Doctors where doctor_id=%s", (doctor_id,)
            )
            row = self.cursor.fetchone()
            if row:
                return True
        except Exception as e:
            print("Get doctor: ",e)
            return False
    

    def schedule_appointment(self, patient_id: int, doctor_id: int) -> bool:
        if not self.get_patient_by_id(patient_id):
            raise PatientNotFoundException()
        if not self.get_doctor_by_id(doctor_id):
            raise DoctorNotFoundException()

        appointment_date = str(datetime.datetime.now())
        status = "SCHEDULED"
        try:
            self.cursor.execute(
                "insert into Appointments(patient_id, doctor_id, appointment_date, status) values(%s,%s,%s,%s)",
                (patient_id, doctor_id, appointment_date, status)
            )
            self.conn.commit()
            return self.cursor.rowcount > 0
        except Exception as e:
            print("schedule appointment error: ",e)
            return False
    

    def generate_payment(self, payment: Payment) -> bool:
        if payment.amount <= 0:
            raise InvalidPaymentAmountException()
        try:
            self.cursor.execute(
                "insert into Payments(appointment_id, payment_date, amount, payment_status) values(%s,%s,%s,%s)",
                (payment.appointment_id, payment.payment_date, payment.amount, payment.payment_status)
            )
            self.conn.commit()
            return self.cursor.rowcount > 0
        except Exception as e:
            print("Generate payemnt: ",e)
            return False
    

    def get_all_payments(self) -> List[Payment]:
        try:
            self.cursor.execute("select * from Payments order by payment_date")
            rows = self.cursor.fetchall()
            payments = []
            if rows:
                for row in rows:
                    payments.append(Payment(row[0], row[1], str(row[2]), row[3], row[4]))
            else:
                print("No payment records found")
        except Exception as e:
            print("Get all payments: ",e)
        return payments
    

    def update_payment_status(self, payment_id:int, new_status:str) -> bool:
        allowed_statuses = ["PAID", "PENDING", "PARTIALLY PAID", "CANCELLED"]
        if new_status not in allowed_statuses:
            print("Status is not allowed.")
            return False
        try:
            self.cursor.execute(
                "update Payments set payment_status= %s where payment_id=%s", (new_status, payment_id)
            )
            self.conn.commit()
            return True
        except Exception as e:
            print("update payment status: ", e)
            return False
    

    def get_patient_appointments(self, patient_id:int) -> List[Appointment]:
        if not self.get_patient_by_id(patient_id):
            raise PatientNotFoundException()
        appointments = []
        try:
            self.cursor.execute(
                "select * from Appointments where patient_id=%s", (patient_id,)
            )
            rows = self.cursor.fetchall()
            if rows:
                for row in rows:
                    appointments.append(Appointment(row[0], row[1], row[2], str(row[3]), row[4]))
            else:
                print("No appointment records for that patient.")
        except Exception as e:
            print("get patient appointment : ",e )
        return appointments


    def close(self):
        if self.cursor:
            self.cursor.close()
        DBConnection.close_connection()


