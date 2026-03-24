# appointment-service/main.py
from fastapi import FastAPI, HTTPException, status
from models import Appointment, AppointmentCreate, AppointmentUpdate
from service import AppointmentService
from typing import List

app = FastAPI(title="Appointment Microservice", version="1.0.0", description="Manages appointments in the Health Management System")

appointment_service = AppointmentService()

@app.get("/")
def read_root():
    return {"message": "Appointment Microservice is running", "service": "appointment", "port": 8003}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "appointment-service"}

@app.get("/api/appointments", response_model=List[Appointment], tags=["Appointments"])
def get_all_appointments():
    """Get all appointments"""
    return appointment_service.get_all()

@app.get("/api/appointments/{appointment_id}", response_model=Appointment, tags=["Appointments"])
def get_appointment(appointment_id: int):
    """Get an appointment by ID"""
    appointment = appointment_service.get_by_id(appointment_id)
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return appointment

@app.post("/api/appointments", response_model=Appointment, status_code=status.HTTP_201_CREATED, tags=["Appointments"])
def create_appointment(appointment: AppointmentCreate):
    """Create a new appointment"""
    return appointment_service.create(appointment)

@app.put("/api/appointments/{appointment_id}", response_model=Appointment, tags=["Appointments"])
def update_appointment(appointment_id: int, appointment: AppointmentUpdate):
    """Update an appointment"""
    updated = appointment_service.update(appointment_id, appointment)
    if not updated:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return updated

@app.delete("/api/appointments/{appointment_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Appointments"])
def delete_appointment(appointment_id: int):
    """Delete an appointment"""
    success = appointment_service.delete(appointment_id)
    if not success:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return None
