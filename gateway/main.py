# gateway/main.py
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import httpx
from typing import Any

app = FastAPI(
    title="Health Management System - API Gateway",
    version="1.0.0",
    description="""
## API Gateway for Health Management System

This gateway provides a **single unified entry point** for all microservices.
Instead of accessing multiple ports, all requests go through **port 8000**.

### Available Microservices:
- **Patient Service** (internal: port 8001) → `/gateway/patients`
- **Doctor Service** (internal: port 8002) → `/gateway/doctors`
- **Appointment Service** (internal: port 8003) → `/gateway/appointments`
- **Prescription Service** (internal: port 8004) → `/gateway/prescriptions`
    """
)

# Service URLs - all internal microservices
SERVICES = {
    "patient": "http://localhost:8001",
    "doctor": "http://localhost:8002",
    "appointment": "http://localhost:8003",
    "prescription": "http://localhost:8004",
}

async def forward_request(service: str, path: str, method: str, **kwargs) -> Any:
    """Forward request to the appropriate microservice"""
    if service not in SERVICES:
        raise HTTPException(status_code=404, detail=f"Service '{service}' not found")

    url = f"{SERVICES[service]}{path}"

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            if method == "GET":
                response = await client.get(url, **kwargs)
            elif method == "POST":
                response = await client.post(url, **kwargs)
            elif method == "PUT":
                response = await client.put(url, **kwargs)
            elif method == "DELETE":
                response = await client.delete(url, **kwargs)
            else:
                raise HTTPException(status_code=405, detail="Method not allowed")

            if response.status_code == 204:
                return JSONResponse(content=None, status_code=204)

            return JSONResponse(
                content=response.json() if response.text else None,
                status_code=response.status_code
            )
        except httpx.RequestError as e:
            raise HTTPException(status_code=503, detail=f"Service unavailable: {str(e)}")


@app.get("/", tags=["Gateway"])
def read_root():
    return {
        "message": "Health Management System - API Gateway is running",
        "available_services": list(SERVICES.keys()),
        "gateway_port": 8000,
        "note": "All microservices are accessible through this single gateway on port 8000"
    }

@app.get("/health", tags=["Gateway"])
async def gateway_health():
    """Check health of all microservices"""
    results = {}
    async with httpx.AsyncClient(timeout=5.0) as client:
        for service, url in SERVICES.items():
            try:
                response = await client.get(f"{url}/health")
                results[service] = "healthy" if response.status_code == 200 else "unhealthy"
            except Exception:
                results[service] = "unreachable"
    return {"gateway": "healthy", "services": results}


# ─────────────────────────────────────────────
# Patient Routes
# ─────────────────────────────────────────────
@app.get("/gateway/patients", tags=["Patients via Gateway"])
async def get_all_patients():
    """Get all patients through gateway"""
    return await forward_request("patient", "/api/patients", "GET")

@app.get("/gateway/patients/{patient_id}", tags=["Patients via Gateway"])
async def get_patient(patient_id: int):
    """Get a patient by ID through gateway"""
    return await forward_request("patient", f"/api/patients/{patient_id}", "GET")

@app.post("/gateway/patients", tags=["Patients via Gateway"])
async def create_patient(request: Request):
    """Create a new patient through gateway"""
    body = await request.json()
    return await forward_request("patient", "/api/patients", "POST", json=body)

@app.put("/gateway/patients/{patient_id}", tags=["Patients via Gateway"])
async def update_patient(patient_id: int, request: Request):
    """Update a patient through gateway"""
    body = await request.json()
    return await forward_request("patient", f"/api/patients/{patient_id}", "PUT", json=body)

@app.delete("/gateway/patients/{patient_id}", tags=["Patients via Gateway"])
async def delete_patient(patient_id: int):
    """Delete a patient through gateway"""
    return await forward_request("patient", f"/api/patients/{patient_id}", "DELETE")


# ─────────────────────────────────────────────
# Doctor Routes
# ─────────────────────────────────────────────
@app.get("/gateway/doctors", tags=["Doctors via Gateway"])
async def get_all_doctors():
    """Get all doctors through gateway"""
    return await forward_request("doctor", "/api/doctors", "GET")

@app.get("/gateway/doctors/{doctor_id}", tags=["Doctors via Gateway"])
async def get_doctor(doctor_id: int):
    """Get a doctor by ID through gateway"""
    return await forward_request("doctor", f"/api/doctors/{doctor_id}", "GET")

@app.post("/gateway/doctors", tags=["Doctors via Gateway"])
async def create_doctor(request: Request):
    """Create a new doctor through gateway"""
    body = await request.json()
    return await forward_request("doctor", "/api/doctors", "POST", json=body)

@app.put("/gateway/doctors/{doctor_id}", tags=["Doctors via Gateway"])
async def update_doctor(doctor_id: int, request: Request):
    """Update a doctor through gateway"""
    body = await request.json()
    return await forward_request("doctor", f"/api/doctors/{doctor_id}", "PUT", json=body)

@app.delete("/gateway/doctors/{doctor_id}", tags=["Doctors via Gateway"])
async def delete_doctor(doctor_id: int):
    """Delete a doctor through gateway"""
    return await forward_request("doctor", f"/api/doctors/{doctor_id}", "DELETE")


# ─────────────────────────────────────────────
# Appointment Routes
# ─────────────────────────────────────────────
@app.get("/gateway/appointments", tags=["Appointments via Gateway"])
async def get_all_appointments():
    """Get all appointments through gateway"""
    return await forward_request("appointment", "/api/appointments", "GET")

@app.get("/gateway/appointments/{appointment_id}", tags=["Appointments via Gateway"])
async def get_appointment(appointment_id: int):
    """Get an appointment by ID through gateway"""
    return await forward_request("appointment", f"/api/appointments/{appointment_id}", "GET")

@app.post("/gateway/appointments", tags=["Appointments via Gateway"])
async def create_appointment(request: Request):
    """Create a new appointment through gateway"""
    body = await request.json()
    return await forward_request("appointment", "/api/appointments", "POST", json=body)

@app.put("/gateway/appointments/{appointment_id}", tags=["Appointments via Gateway"])
async def update_appointment(appointment_id: int, request: Request):
    """Update an appointment through gateway"""
    body = await request.json()
    return await forward_request("appointment", f"/api/appointments/{appointment_id}", "PUT", json=body)

@app.delete("/gateway/appointments/{appointment_id}", tags=["Appointments via Gateway"])
async def delete_appointment(appointment_id: int):
    """Delete an appointment through gateway"""
    return await forward_request("appointment", f"/api/appointments/{appointment_id}", "DELETE")


# ─────────────────────────────────────────────
# Prescription Routes
# ─────────────────────────────────────────────
@app.get("/gateway/prescriptions", tags=["Prescriptions via Gateway"])
async def get_all_prescriptions():
    """Get all prescriptions through gateway"""
    return await forward_request("prescription", "/api/prescriptions", "GET")

@app.get("/gateway/prescriptions/{prescription_id}", tags=["Prescriptions via Gateway"])
async def get_prescription(prescription_id: int):
    """Get a prescription by ID through gateway"""
    return await forward_request("prescription", f"/api/prescriptions/{prescription_id}", "GET")

@app.post("/gateway/prescriptions", tags=["Prescriptions via Gateway"])
async def create_prescription(request: Request):
    """Create a new prescription through gateway"""
    body = await request.json()
    return await forward_request("prescription", "/api/prescriptions", "POST", json=body)

@app.put("/gateway/prescriptions/{prescription_id}", tags=["Prescriptions via Gateway"])
async def update_prescription(prescription_id: int, request: Request):
    """Update a prescription through gateway"""
    body = await request.json()
    return await forward_request("prescription", f"/api/prescriptions/{prescription_id}", "PUT", json=body)

@app.delete("/gateway/prescriptions/{prescription_id}", tags=["Prescriptions via Gateway"])
async def delete_prescription(prescription_id: int):
    """Delete a prescription through gateway"""
    return await forward_request("prescription", f"/api/prescriptions/{prescription_id}", "DELETE")
