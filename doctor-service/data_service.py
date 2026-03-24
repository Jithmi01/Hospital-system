# doctor-service/data_service.py
from models import Doctor

class DoctorMockDataService:
    def __init__(self):
        self.doctors = [
            Doctor(id=1, name="Dr. Suresh Karunaratne", specialization="Cardiology", email="suresh@hospital.com", phone="0111234567", license_number="SL-MED-001", years_of_experience=15, available=True),
            Doctor(id=2, name="Dr. Priya Navaratnam", specialization="Neurology", email="priya@hospital.com", phone="0119876543", license_number="SL-MED-002", years_of_experience=10, available=True),
            Doctor(id=3, name="Dr. Amal Wickramasinghe", specialization="General Medicine", email="amal@hospital.com", phone="0112345678", license_number="SL-MED-003", years_of_experience=8, available=False),
        ]
        self.next_id = 4

    def get_all_doctors(self):
        return self.doctors

    def get_doctor_by_id(self, doctor_id: int):
        return next((d for d in self.doctors if d.id == doctor_id), None)

    def add_doctor(self, doctor_data):
        new_doctor = Doctor(id=self.next_id, **doctor_data.model_dump())
        self.doctors.append(new_doctor)
        self.next_id += 1
        return new_doctor

    def update_doctor(self, doctor_id: int, doctor_data):
        doctor = self.get_doctor_by_id(doctor_id)
        if doctor:
            update_data = doctor_data.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(doctor, key, value)
            return doctor
        return None

    def delete_doctor(self, doctor_id: int):
        doctor = self.get_doctor_by_id(doctor_id)
        if doctor:
            self.doctors.remove(doctor)
            return True
        return False
