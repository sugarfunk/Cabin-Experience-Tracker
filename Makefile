.PHONY: help up down logs build clean restart backend-logs frontend-logs db-shell

help:
	@echo "Mountain Cabin Review System - Available Commands"
	@echo "=================================================="
	@echo "make up          - Start all services"
	@echo "make down        - Stop all services"
	@echo "make logs        - View all logs"
	@echo "make build       - Build/rebuild containers"
	@echo "make clean       - Stop and remove all containers and volumes"
	@echo "make restart     - Restart all services"
	@echo "make backend-logs - View backend logs"
	@echo "make frontend-logs - View frontend logs"
	@echo "make db-shell    - Open PostgreSQL shell"
	@echo "make test        - Run tests"

up:
	docker-compose up -d
	@echo "\n✅ Services started!"
	@echo "Frontend: http://localhost:3000"
	@echo "Backend: http://localhost:8000"
	@echo "API Docs: http://localhost:8000/api/docs"
	@echo "MinIO Console: http://localhost:9001"

down:
	docker-compose down

logs:
	docker-compose logs -f

build:
	docker-compose build

clean:
	docker-compose down -v
	@echo "⚠️  All data has been removed!"

restart:
	docker-compose restart

backend-logs:
	docker-compose logs -f backend

frontend-logs:
	docker-compose logs -f frontend

db-shell:
	docker-compose exec postgres psql -U cabin_user -d cabin_tracker

test:
	docker-compose exec backend pytest
