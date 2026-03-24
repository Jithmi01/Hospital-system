# prescription-service/service.py
from data_service import PrescriptionMockDataService

class PrescriptionService:
    def __init__(self):
        self.data_service = PrescriptionMockDataService()

    def get_all(self):
        return self.data_service.get_all_prescriptions()

    def get_by_id(self, prescription_id: int):
        return self.data_service.get_prescription_by_id(prescription_id)

    def create(self, prescription_data):
        return self.data_service.add_prescription(prescription_data)

    def update(self, prescription_id: int, prescription_data):
        return self.data_service.update_prescription(prescription_id, prescription_data)

    def delete(self, prescription_id: int):
        return self.data_service.delete_prescription(prescription_id)
