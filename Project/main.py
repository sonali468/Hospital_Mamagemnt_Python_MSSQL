from dao.service_center_repository_impl import ServiceCenterRepositoryImpl

from model.patient import Patient
from model.doctor import Doctor
from model.appointment import Appointment
from model.payment import Payment

from exception.invalid_payment_amount_exception import InvalidPaymentAmountException
from exception.invalid_consultation_fee_exception import InvalidConsultationFeeException
from exception.patient_not_found_exception import PatientNotFoundException
from exception.doctor_not_found_exception import DoctorNotFoundException

import datetime


class HospitalApp:

    def __init__(self):
        self.repo = ServiceCenterRepositoryImpl()

    def add_patient(self):
        try:
            name = input("Enter patient name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")
            address = input("Enter address: ")

            patient = Patient(name=name, phone=phone, email=email, address=address)

            if self.repo.add_patient(patient):
                print("Patient added successfully.")
            else:
                print("Failed to add patient.")

        except Exception as e:
            print("Error:", e)


    def add_doctor(self):
        try:
            name = input("Enter doctor name: ")
            specialization = input("Enter specialization: ")
            fee = float(input("Enter consultation fee: "))

            doctor = Doctor(None, name, specialization, fee)

            if self.repo.add_doctor(doctor):
                print("Doctor added successfully.")
            else:
                print("Failed to add doctor.")

        except InvalidConsultationFeeException as e:
            print(e)
        except Exception as e:
            print("Error:", e)

    def schedule_appointment(self):
        try:
            patient_id = int(input("Enter patient ID: "))
            doctor_id = int(input("Enter doctor ID: "))

            if self.repo.schedule_appointment(patient_id, doctor_id):
                print("Appointment scheduled successfully.")
            else:
                print("Failed to schedule appointment.")

        except PatientNotFoundException as e:
            print(e)
        except DoctorNotFoundException as e:
            print(e)
        except Exception as e:
            print("Error:", e)


    def generate_payment(self):
        try:
            appointment_id = int(input("Enter appointment ID: "))
            amount = float(input("Enter amount: "))

            payment = Payment(
                None,
                appointment_id,
                str(datetime.datetime.now()),
                amount,
                "PENDING"
            )

            if self.repo.generate_payment(payment):
                print("Payment generated successfully.")
            else:
                print("Failed to generate payment.")

        except InvalidPaymentAmountException as e:
            print(e)
        except Exception as e:
            print("Error:", e)


    def view_all_payments(self):
        try:
            payments = self.repo.get_all_payments()

            if payments:
                print("\n{:<12} {:<15} {:<25} {:<12} {:<20}".format(
                    "Payment ID", "Appointment ID", "Payment Date", "Amount", "Status"
                ))
                print("-" * 85)

                for payment in payments:
                    print("{:<12} {:<15} {:<25} {:<12} {:<20}".format(
                        payment.payment_id,
                        payment.appointment_id,
                        str(payment.payment_date),
                        payment.amount,
                        payment.payment_status
                    ))
            else:
                print("No payments found.")

        except Exception as e:
            print("Error:", e)


    def update_payment_status(self):
        try:
            payment_id = int(input("Enter payment ID: "))
            status = input("Enter new status (PAID/PENDING/PARTIALLY PAID/CANCELLED): ")

            if self.repo.update_payment_status(payment_id, status):
                print("Payment status updated successfully.")
            else:
                print("Failed to update payment status.")

        except Exception as e:
            print("Error:", e)

    def view_patient_appointments(self):
        try:
            patient_id = int(input("Enter patient ID: "))

            appointments = self.repo.get_patient_appointments(patient_id)

            if appointments:
                print("\n{:<12} {:<12} {:<20} {:<15}".format(
                    "ID", "Doctor ID", "Date", "Status"
                ))
                print("-" * 65)

                for appt in appointments:
                    print("{:<12} {:<12} {:<20} {:<15}".format(
                        appt.patient_id,
                        appt.doctor_id,
                        appt.appointment_date,
                        appt.status
                    ))
            else:
                print("No appointments found.")

        except PatientNotFoundException as e:
            print(e)
        except Exception as e:
            print("Error:", e)


    def run(self):

        while True:
            print("\n====== HOSPITAL MANAGEMENT SYSTEM ======")
            print("1. Add Patient")
            print("2. Add Doctor")
            print("3. Schedule Appointment")
            print("4. Generate Payment")
            print("5. View All Payments")
            print("6. Update Payment Status")
            print("7. View Patient Appointments")
            print("8. Exit")

            choice = input("Enter your choice (1-8): ")

            if choice == "1":
                self.add_patient()
            elif choice == "2":
                self.add_doctor()
            elif choice == "3":
                self.schedule_appointment()
            elif choice == "4":
                self.generate_payment()
            elif choice == "5":
                self.view_all_payments()
            elif choice == "6":
                self.update_payment_status()
            elif choice == "7":
                self.view_patient_appointments()
            elif choice == "8":
                print("Exiting...")
                break
            else:
                print("Invalid choice. Try again.")


if __name__ == "__main__":
    app = HospitalApp()
    app.run()