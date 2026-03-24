# doctor-service/models.py
from pydantic import BaseModel
from typing import Optional

class Doctor(BaseModel):
    id: int
    name: str
    specialization: str
    email: str
    phone: str
    license_number: str
    years_of_experience: int
    available: bool

class DoctorCreate(BaseModel):
    name: str
    specialization: str
    email: str
    phone: str
    license_number: str
    years_of_experience: int
    available: bool = True

class DoctorUpdate(BaseModel):
    name: Optional[str] = None
    specialization: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    license_number: Optional[str] = None
    years_of_experience: Optional[int] = None
    available: Optional[bool] = None
