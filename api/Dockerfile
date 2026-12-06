FROM python:3.12-slim

WORKDIR /app

# Instalar curl para el healthcheck
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*

COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ .

# Usuario no privilegiado (buena práctica DevSecOps)
RUN useradd -m appuser
USER appuser

EXPOSE 5000

CMD ["python", "app.py"]