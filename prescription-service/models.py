# prescription-service/models.py
from pydantic import BaseModel
from typing import Optional

class Prescription(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    patient_name: str
    doctor_name: str
    medication: str
    dosage: str
    frequency: str
    duration: str
    notes: str
    issued_date: str

class PrescriptionCreate(BaseModel):
    patient_id: int
    doctor_id: int
    patient_name: str
    doctor_name: str
    medication: str
    dosage: str
    frequency: str
    duration: str
    notes: str
    issued_date: str

class PrescriptionUpdate(BaseModel):
    patient_id: Optional[int] = None
    doctor_id: Optional[int] = None
    patient_name: Optional[str] = None
    doctor_name: Optional[str] = None
    medication: Optional[str] = None
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    duration: Optional[str] = None
    notes: Optional[str] = None
    issued_date: Optional[str] = None
