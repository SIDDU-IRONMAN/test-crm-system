# Nexus CRM Makefile

# Ports
BACKEND_PORT=8000
FRONTEND_PORT=5173

.PHONY: help install seed start stop restart status clean

help:
	@echo "Usage:"
	@echo "  make install  - Install dependencies for backend and frontend"
	@echo "  make seed     - Run the database seeding script"
	@echo "  make start    - Start both backend and frontend"
	@echo "  make stop     - Stop backend and frontend"
	@echo "  make restart  - Stop and then start the services"
	@echo "  make status   - Check if services are running"
	@echo "  make clean    - Remove logs and temporary files"

install:
	@echo "Installing backend dependencies..."
	cd crm-system/backend && pip install -r requirements.txt
	@echo "Installing frontend dependencies..."
	cd crm-system/frontend && npm install

seed:
	@echo "Seeding the database..."
	cd crm-system/backend && python3 seed.py

start: stop
	@echo "Starting Backend (FastAPI) on port $(BACKEND_PORT)..."
	@cd crm-system/backend && uvicorn app.main:app --host 0.0.0.0 --port $(BACKEND_PORT) > backend.log 2>&1 & echo $$! > backend.pid
	@echo "Starting Frontend (Vite) on port $(FRONTEND_PORT)..."
	@cd crm-system/frontend && npm run dev -- --port $(FRONTEND_PORT) --strictPort > frontend.log 2>&1 & echo $$! > frontend.pid
	@sleep 2
	@echo "Services started!"
	@echo "  Backend: http://localhost:$(BACKEND_PORT)"
	@echo "  Frontend: http://localhost:$(FRONTEND_PORT)"
	@echo "  Logs: crm-system/backend/backend.log, crm-system/frontend/frontend.log"

stop:
	@echo "Stopping processes on ports $(BACKEND_PORT) and $(FRONTEND_PORT)..."
	@lsof -ti:$(BACKEND_PORT) | xargs kill -9 2>/dev/null || true
	@lsof -ti:$(FRONTEND_PORT) | xargs kill -9 2>/dev/null || true
	@if [ -f crm-system/backend/backend.pid ]; then kill -9 `cat crm-system/backend/backend.pid` 2>/dev/null || true; rm crm-system/backend/backend.pid; fi
	@if [ -f crm-system/frontend/frontend.pid ]; then kill -9 `cat crm-system/frontend/frontend.pid` 2>/dev/null || true; rm crm-system/frontend/frontend.pid; fi
	@echo "All services stopped."

restart: stop start

status:
	@lsof -i :$(BACKEND_PORT) -i :$(FRONTEND_PORT) || echo "No services running on ports $(BACKEND_PORT) or $(FRONTEND_PORT)"

clean:
	rm -f crm-system/backend/backend.log crm-system/frontend/frontend.log crm-system/backend/backend.pid crm-system/frontend/frontend.pid
	rm -rf crm-system/backend/__pycache__ crm-system/frontend/dist crm-system/backend/crm.db
