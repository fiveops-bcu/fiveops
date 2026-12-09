# Small official Python base image
FROM python:3.12-slim
LABEL org.opencontainers.image.source="https://github.com/fiveops-bcu/fiveops"
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
# Patch vulnerable Debian system packages
RUN apt-get update && \
    apt-get install -y --only-upgrade \
        libc6 libc-bin libzstd1 zlib1g libssl3t64 openssl openssl-provider-legacy && \
    rm -rf /var/lib/apt/lists/*

# Install packages first, so Docker can reuse this layer
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Then copy only the application code
COPY app/ app/

# Never run as root inside the container
RUN useradd --create-home --uid 10001 appuser
USER appuser

EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "1", \
     "--threads", "4", "app:create_app()"]

