# patient-service/main.py
from fastapi import FastAPI, HTTPException, status
from models import Patient, PatientCreate, PatientUpdate
from service import PatientService
from typing import List

app = FastAPI(title="Patient Microservice", version="1.0.0", description="Manages patient records in the Health Management System")

patient_service = PatientService()

@app.get("/")
def read_root():
    return {"message": "Patient Microservice is running", "service": "patient", "port": 8001}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "patient-service"}

@app.get("/api/patients", response_model=List[Patient], tags=["Patients"])
def get_all_patients():
    """Get all patients"""
    return patient_service.get_all()

@app.get("/api/patients/{patient_id}", response_model=Patient, tags=["Patients"])
def get_patient(patient_id: int):
    """Get a patient by ID"""
    patient = patient_service.get_by_id(patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient

@app.post("/api/patients", response_model=Patient, status_code=status.HTTP_201_CREATED, tags=["Patients"])
def create_patient(patient: PatientCreate):
    """Create a new patient"""
    return patient_service.create(patient)

@app.put("/api/patients/{patient_id}", response_model=Patient, tags=["Patients"])
def update_patient(patient_id: int, patient: PatientUpdate):
    """Update a patient"""
    updated = patient_service.update(patient_id, patient)
    if not updated:
        raise HTTPException(status_code=404, detail="Patient not found")
    return updated

@app.delete("/api/patients/{patient_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Patients"])
def delete_patient(patient_id: int):
    """Delete a patient"""
    success = patient_service.delete(patient_id)
    if not success:
        raise HTTPException(status_code=404, detail="Patient not found")
    return None
