"""Simple Flask web app used for the DevOps mini project.

Endpoints:
  /         -> welcome message
  /tasks    -> sample list of tasks (JSON)
  /health   -> health check used by Kubernetes probes
  /metrics  -> Prometheus metrics
"""
import os
import socket
import time

from flask import Flask, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0")

REQUEST_COUNT = Counter(
    "app_requests_total", "Total HTTP requests", ["method", "endpoint", "status"]
)
REQUEST_LATENCY = Histogram(
    "app_request_latency_seconds", "Request latency in seconds", ["endpoint"]
)

TASKS = [
    {"id": 1, "title": "Write code", "done": True},
    {"id": 2, "title": "Run CI pipeline", "done": True},
    {"id": 3, "title": "Deploy to Kubernetes", "done": True},
    {"id": 4, "title": "Monitor with Prometheus and Grafana", "done": False},
]


@app.before_request
def start_timer():
    request.start_time = time.time()


@app.after_request
def record_metrics(response):
    if request.path != "/metrics":
        REQUEST_LATENCY.labels(request.path).observe(time.time() - request.start_time)
        REQUEST_COUNT.labels(request.method, request.path, response.status_code).inc()
    return response


@app.route("/")
def home():
    return jsonify(
        message="Hello from the DevOps Mini Project!",
        version=APP_VERSION,
        pod=socket.gethostname(),
    )


@app.route("/tasks")
def tasks():
    return jsonify(tasks=TASKS, count=len(TASKS))


@app.route("/health")
def health():
    return jsonify(status="UP")


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
