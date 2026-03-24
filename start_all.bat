@echo off
echo Starting Health Management System Microservices...
echo.

start "Patient Service" cmd /k "cd patient-service && uvicorn main:app --reload --port 8001"
timeout /t 2 >nul

start "Doctor Service" cmd /k "cd doctor-service && uvicorn main:app --reload --port 8002"
timeout /t 2 >nul

start "Appointment Service" cmd /k "cd appointment-service && uvicorn main:app --reload --port 8003"
timeout /t 2 >nul

start "Prescription Service" cmd /k "cd prescription-service && uvicorn main:app --reload --port 8004"
timeout /t 3 >nul

start "API Gateway" cmd /k "cd gateway && uvicorn main:app --reload --port 8000"
timeout /t 2 >nul

echo.
echo All services started!
echo.
echo API Gateway:          http://localhost:8000/docs
echo Patient Service:      http://localhost:8001/docs
echo Doctor Service:       http://localhost:8002/docs
echo Appointment Service:  http://localhost:8003/docs
echo Prescription Service: http://localhost:8004/docs
echo.
pause
