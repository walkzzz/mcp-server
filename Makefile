.PHONY: install test run dev db-migrate db-upgrade db-downgrade docker-build docker-run clean crawl stats

# Install dependencies
install:
	pip install -r requirements.txt

# Run tests
test:
	pytest

# Run the application
run:
	python -m scripts.start_server

# Run the application in development mode
dev:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Initialize the database
init-db:
	python -m scripts.init_db

# Create a new database migration
# Usage: make db-migrate m="migration message"
db-migrate:
	alembic revision --autogenerate -m "${m}"

# Upgrade the database
db-upgrade:
	alembic upgrade head

# Downgrade the database
db-downgrade:
	alembic downgrade -1

# Build the Docker image
docker-build:
	docker build -t free-api-finder .

# Run the Docker container
docker-run:
	docker run -p 8000:8000 free-api-finder

# Crawl and update APIs
crawl:
	python -m app.cli crawl

# Show database statistics
stats:
	python -m app.cli stats

# Clean up temporary files and directories
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov
	rm -rf logs/*.log