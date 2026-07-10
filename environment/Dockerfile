FROM python:3.11-slim@sha256:c0604b7ea264426543b5937803a6bc4552cf3f33967963ec1846b0a6e9a68a57

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
