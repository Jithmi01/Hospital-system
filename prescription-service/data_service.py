# prescription-service/data_service.py
from models import Prescription

class PrescriptionMockDataService:
    def __init__(self):
        self.prescriptions = [
            Prescription(id=1, patient_id=1, doctor_id=1, patient_name="Alice Johnson", doctor_name="Dr. Suresh Karunaratne", medication="Atorvastatin", dosage="20mg", frequency="Once daily", duration="3 months", notes="Take at night with water", issued_date="2026-03-15"),
            Prescription(id=2, patient_id=2, doctor_id=2, patient_name="Bob Fernando", doctor_name="Dr. Priya Navaratnam", medication="Sumatriptan", dosage="50mg", frequency="As needed for migraines", duration="1 month", notes="Max 2 doses per day", issued_date="2026-03-18"),
            Prescription(id=3, patient_id=3, doctor_id=3, patient_name="Carol Perera", doctor_name="Dr. Amal Wickramasinghe", medication="Amoxicillin", dosage="500mg", frequency="Three times daily", duration="7 days", notes="Complete the full course", issued_date="2026-03-20"),
        ]
        self.next_id = 4

    def get_all_prescriptions(self):
        return self.prescriptions

    def get_prescription_by_id(self, prescription_id: int):
        return next((p for p in self.prescriptions if p.id == prescription_id), None)

    def add_prescription(self, prescription_data):
        new_prescription = Prescription(id=self.next_id, **prescription_data.model_dump())
        self.prescriptions.append(new_prescription)
        self.next_id += 1
        return new_prescription

    def update_prescription(self, prescription_id: int, prescription_data):
        prescription = self.get_prescription_by_id(prescription_id)
        if prescription:
            update_data = prescription_data.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(prescription, key, value)
            return prescription
        return None

    def delete_prescription(self, prescription_id: int):
        prescription = self.get_prescription_by_id(prescription_id)
        if prescription:
            self.prescriptions.remove(prescription)
            return True
        return False
