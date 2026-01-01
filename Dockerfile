# Use Python 3.9 as the base image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies (including Pillow requirements)
RUN apt-get update && apt-get install -y \
    gcc \
    libjpeg-dev \
    zlib1g-dev \
    libpng-dev \
    libfreetype6-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt gunicorn python-dotenv

# Create necessary directories
RUN mkdir -p /app/ssl && \
    chmod 700 /app/ssl

# Keep working directory at /app (where manage.py will be mounted)
WORKDIR /app

# Note: Application code will be mounted via docker-compose volume
# Static files will be collected at runtime in the docker-compose command
# Running as root to avoid permission issues with mounted volumes

# Expose port 5000 for Django/Gunicorn
EXPOSE 5000

# Start the Django application with Gunicorn
# Note: finodax.wsgi refers to finodax/finodax/wsgi.py
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "3", "--timeout", "120", "--chdir", "/app", "finodax.wsgi:application"]