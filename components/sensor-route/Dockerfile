FROM python:3.13-slim


ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Systemabhängigkeiten (optional)
RUN apt-get update && apt-get install -y \
    build-essential \
 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

WORKDIR /app/src

# Startbefehl 
CMD ["python","-m", "main"]
