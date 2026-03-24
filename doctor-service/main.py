# doctor-service/main.py
from fastapi import FastAPI, HTTPException, status
from models import Doctor, DoctorCreate, DoctorUpdate
from service import DoctorService
from typing import List

app = FastAPI(title="Doctor Microservice", version="1.0.0", description="Manages doctor profiles in the Health Management System")

doctor_service = DoctorService()

@app.get("/")
def read_root():
    return {"message": "Doctor Microservice is running", "service": "doctor", "port": 8002}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "doctor-service"}

@app.get("/api/doctors", response_model=List[Doctor], tags=["Doctors"])
def get_all_doctors():
    """Get all doctors"""
    return doctor_service.get_all()

@app.get("/api/doctors/{doctor_id}", response_model=Doctor, tags=["Doctors"])
def get_doctor(doctor_id: int):
    """Get a doctor by ID"""
    doctor = doctor_service.get_by_id(doctor_id)
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return doctor

@app.post("/api/doctors", response_model=Doctor, status_code=status.HTTP_201_CREATED, tags=["Doctors"])
def create_doctor(doctor: DoctorCreate):
    """Create a new doctor"""
    return doctor_service.create(doctor)

@app.put("/api/doctors/{doctor_id}", response_model=Doctor, tags=["Doctors"])
def update_doctor(doctor_id: int, doctor: DoctorUpdate):
    """Update a doctor"""
    updated = doctor_service.update(doctor_id, doctor)
    if not updated:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return updated

@app.delete("/api/doctors/{doctor_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Doctors"])
def delete_doctor(doctor_id: int):
    """Delete a doctor"""
    success = doctor_service.delete(doctor_id)
    if not success:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return None
