FROM python:3.14-alpine

WORKDIR /app

# Install system dependencies
RUN apk add --no-cache \
    gcc \
    libc-dev \
    libffi-dev \
    bash openssl

# Create virtual environment and install Python packages
RUN python -m venv /app/venv
ENV PATH="/app/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# Copy application code
COPY ./coffeLog /app/coffeLog

# Expose Django port
EXPOSE 8000

# Health check for postgres dependency
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s \
    CMD wget --quiet --tries=1 --spider http://localhost:8000/api/pourings/ || exit 1

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
