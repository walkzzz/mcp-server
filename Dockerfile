# Use Python 3.9 as the base image
FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the port the app runs on
EXPOSE 8000

# Create a non-root user
RUN useradd --create-home --shell /bin/bash appuser
USER appuser

# Run the application
CMD ["python", "-m", "scripts.start_server"]