# Dockerfile cho V6.0
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
CMD ["python", "V6_MAIN_PIPELINE.py"]
