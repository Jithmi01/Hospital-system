#!/bin/bash
echo "Starting Health Management System Microservices..."

cd patient-service && uvicorn main:app --reload --port 8001 &
sleep 1
cd ../doctor-service && uvicorn main:app --reload --port 8002 &
sleep 1
cd ../appointment-service && uvicorn main:app --reload --port 8003 &
sleep 1
cd ../prescription-service && uvicorn main:app --reload --port 8004 &
sleep 2
cd ../gateway && uvicorn main:app --reload --port 8000 &

echo ""
echo "All services started!"
echo ""
echo "API Gateway:          http://localhost:8000/docs"
echo "Patient Service:      http://localhost:8001/docs"
echo "Doctor Service:       http://localhost:8002/docs"
echo "Appointment Service:  http://localhost:8003/docs"
echo "Prescription Service: http://localhost:8004/docs"
echo ""
echo "Press Ctrl+C to stop all services"
wait
