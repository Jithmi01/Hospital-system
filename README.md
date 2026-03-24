# Health Management System - Microservices Architecture
## IT4020 - Modern Topics in IT | Group Assignment

### Domain: Healthcare
### Microservices:
| Service | Port | Swagger UI |
|---------|------|------------|
| API Gateway | 8000 | http://localhost:8000/docs |
| Patient Service | 8001 | http://localhost:8001/docs |
| Doctor Service | 8002 | http://localhost:8002/docs |
| Appointment Service | 8003 | http://localhost:8003/docs |
| Prescription Service | 8004 | http://localhost:8004/docs |

---

## Setup Instructions

### 1. Install dependencies (once)
```bash
pip install -r requirements.txt
```

### 2. Run all services (open 5 separate terminals)

**Terminal 1 - Patient Service:**
```bash
cd patient-service
uvicorn main:app --reload --port 8001
```

**Terminal 2 - Doctor Service:**
```bash
cd doctor-service
uvicorn main:app --reload --port 8002
```

**Terminal 3 - Appointment Service:**
```bash
cd appointment-service
uvicorn main:app --reload --port 8003
```

**Terminal 4 - Prescription Service:**
```bash
cd prescription-service
uvicorn main:app --reload --port 8004
```

**Terminal 5 - API Gateway:**
```bash
cd gateway
uvicorn main:app --reload --port 8000
```

### 3. Test
- **Direct access**: Visit each service's Swagger UI at its own port
- **Via Gateway**: Visit http://localhost:8000/docs for all services through one port

---

## Architecture
```
Client
  |
  v
API Gateway (Port 8000)
  |
  |---> Patient Service     (Port 8001)
  |---> Doctor Service      (Port 8002)
  |---> Appointment Service (Port 8003)
  └---> Prescription Service (Port 8004)
```

The API Gateway eliminates the need for clients to know about multiple ports.
All requests go through a single entry point: **http://localhost:8000**
