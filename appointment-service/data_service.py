# appointment-service/data_service.py
from models import Appointment

class AppointmentMockDataService:
    def __init__(self):
        self.appointments = [
            Appointment(id=1, patient_id=1, doctor_id=1, patient_name="Alice Johnson", doctor_name="Dr. Suresh Karunaratne", appointment_date="2026-04-01", appointment_time="09:00 AM", reason="Chest pain checkup", status="Scheduled"),
            Appointment(id=2, patient_id=2, doctor_id=2, patient_name="Bob Fernando", doctor_name="Dr. Priya Navaratnam", appointment_date="2026-04-02", appointment_time="11:00 AM", reason="Headaches follow-up", status="Scheduled"),
            Appointment(id=3, patient_id=3, doctor_id=3, patient_name="Carol Perera", doctor_name="Dr. Amal Wickramasinghe", appointment_date="2026-03-20", appointment_time="02:00 PM", reason="Routine checkup", status="Completed"),
        ]
        self.next_id = 4

    def get_all_appointments(self):
        return self.appointments

    def get_appointment_by_id(self, appointment_id: int):
        return next((a for a in self.appointments if a.id == appointment_id), None)

    def add_appointment(self, appointment_data):
        new_appointment = Appointment(id=self.next_id, **appointment_data.model_dump())
        self.appointments.append(new_appointment)
        self.next_id += 1
        return new_appointment

    def update_appointment(self, appointment_id: int, appointment_data):
        appointment = self.get_appointment_by_id(appointment_id)
        if appointment:
            update_data = appointment_data.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(appointment, key, value)
            return appointment
        return None

    def delete_appointment(self, appointment_id: int):
        appointment = self.get_appointment_by_id(appointment_id)
        if appointment:
            self.appointments.remove(appointment)
            return True
        return False
