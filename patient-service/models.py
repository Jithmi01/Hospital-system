# patient-service/models.py
from pydantic import BaseModel
from typing import Optional

class Patient(BaseModel):
    id: int
    name: str
    age: int
    gender: str
    email: str
    phone: str
    blood_type: str
    address: str

class PatientCreate(BaseModel):
    name: str
    age: int
    gender: str
    email: str
    phone: str
    blood_type: str
    address: str

class PatientUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    blood_type: Optional[str] = None
    address: Optional[str] = None
