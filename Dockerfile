FROM python:3.12-slim

LABEL org.opencontainers.image.source=https://github.com/Nayanabenny/devops-mini-project
LABEL org.opencontainers.image.description="DevOps mini project Flask app"

WORKDIR /app

COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

ENV APP_VERSION=1.0
EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "1", "app:app"]
