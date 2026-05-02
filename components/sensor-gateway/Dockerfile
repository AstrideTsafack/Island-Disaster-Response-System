FROM python:3.12-slim
LABEL authors="vilrosedaquiado"

WORKDIR /app

# Systemabhängigkeiten (optional)
RUN apt-get update && apt-get install -y \
    build-essential \
 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

WORKDIR /app/src

COPY . .

# Startbefehl 
CMD ["python", "-m", "app.main"]
