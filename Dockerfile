FROM python:3.10-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 REPLAY=1
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
# Build-time model download and index creation; runtime replay needs no network.
RUN python -m app.ingestion.run
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "interactive_server:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log", "--no-proxy-headers"]
