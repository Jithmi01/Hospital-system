# appointment-service/models.py
from pydantic import BaseModel
from typing import Optional

class Appointment(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    patient_name: str
    doctor_name: str
    appointment_date: str
    appointment_time: str
    reason: str
    status: str

class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    patient_name: str
    doctor_name: str
    appointment_date: str
    appointment_time: str
    reason: str
    status: str = "Scheduled"

class AppointmentUpdate(BaseModel):
    patient_id: Optional[int] = None
    doctor_id: Optional[int] = None
    patient_name: Optional[str] = None
    doctor_name: Optional[str] = None
    appointment_date: Optional[str] = None
    appointment_time: Optional[str] = None
    reason: Optional[str] = None
    status: Optional[str] = None
