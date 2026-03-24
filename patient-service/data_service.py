# patient-service/data_service.py
from models import Patient

class PatientMockDataService:
    def __init__(self):
        self.patients = [
            Patient(id=1, name="Alice Johnson", age=34, gender="Female", email="alice@example.com", phone="0771234567", blood_type="A+", address="123 Main St, Colombo"),
            Patient(id=2, name="Bob Fernando", age=45, gender="Male", email="bob@example.com", phone="0779876543", blood_type="B+", address="456 Galle Rd, Kandy"),
            Patient(id=3, name="Carol Perera", age=28, gender="Female", email="carol@example.com", phone="0712345678", blood_type="O+", address="789 Temple Rd, Galle"),
        ]
        self.next_id = 4

    def get_all_patients(self):
        return self.patients

    def get_patient_by_id(self, patient_id: int):
        return next((p for p in self.patients if p.id == patient_id), None)

    def add_patient(self, patient_data):
        new_patient = Patient(id=self.next_id, **patient_data.model_dump())
        self.patients.append(new_patient)
        self.next_id += 1
        return new_patient

    def update_patient(self, patient_id: int, patient_data):
        patient = self.get_patient_by_id(patient_id)
        if patient:
            update_data = patient_data.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(patient, key, value)
            return patient
        return None

    def delete_patient(self, patient_id: int):
        patient = self.get_patient_by_id(patient_id)
        if patient:
            self.patients.remove(patient)
            return True
        return False
