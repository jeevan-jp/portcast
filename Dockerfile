# syntax=docker/dockerfile:1.6
FROM python:3.12-slim

WORKDIR /app

# System deps for mysqlclient (if you choose mysqlclient). For PyMySQL, these aren't needed.
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential default-libmysqlclient-dev pkg-config wget curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Install deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source
COPY app ./app

EXPOSE 8000

# Default command (overridden by compose)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
