# prescription-service/main.py
from fastapi import FastAPI, HTTPException, status
from models import Prescription, PrescriptionCreate, PrescriptionUpdate
from service import PrescriptionService
from typing import List

app = FastAPI(title="Prescription Microservice", version="1.0.0", description="Manages prescriptions in the Health Management System")

prescription_service = PrescriptionService()

@app.get("/")
def read_root():
    return {"message": "Prescription Microservice is running", "service": "prescription", "port": 8004}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "prescription-service"}

@app.get("/api/prescriptions", response_model=List[Prescription], tags=["Prescriptions"])
def get_all_prescriptions():
    """Get all prescriptions"""
    return prescription_service.get_all()

@app.get("/api/prescriptions/{prescription_id}", response_model=Prescription, tags=["Prescriptions"])
def get_prescription(prescription_id: int):
    """Get a prescription by ID"""
    prescription = prescription_service.get_by_id(prescription_id)
    if not prescription:
        raise HTTPException(status_code=404, detail="Prescription not found")
    return prescription

@app.post("/api/prescriptions", response_model=Prescription, status_code=status.HTTP_201_CREATED, tags=["Prescriptions"])
def create_prescription(prescription: PrescriptionCreate):
    """Create a new prescription"""
    return prescription_service.create(prescription)

@app.put("/api/prescriptions/{prescription_id}", response_model=Prescription, tags=["Prescriptions"])
def update_prescription(prescription_id: int, prescription: PrescriptionUpdate):
    """Update a prescription"""
    updated = prescription_service.update(prescription_id, prescription)
    if not updated:
        raise HTTPException(status_code=404, detail="Prescription not found")
    return updated

@app.delete("/api/prescriptions/{prescription_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Prescriptions"])
def delete_prescription(prescription_id: int):
    """Delete a prescription"""
    success = prescription_service.delete(prescription_id)
    if not success:
        raise HTTPException(status_code=404, detail="Prescription not found")
    return None
