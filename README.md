# DevOps Mini Project – CI/CD + Kubernetes + Monitoring

A small Flask app taken from code to a monitored Kubernetes deployment.

| Part | Tool | Files |
|------|------|-------|
| App + tests | Python Flask, pytest | `app/` |
| Container | Docker | `Dockerfile` |
| CI/CD | GitHub Actions | `.github/workflows/ci-cd.yml` |
| Orchestration | Kubernetes | `k8s/app.yaml` |
| Monitoring | Prometheus + Grafana | `monitoring/` |

## Pipeline

`push to main` → **1. Build & Test** (pytest) → **2. Docker Build & Push** (GHCR) → **3. Deploy to Kubernetes** (kind cluster, smoke test, Prometheus check)

## Run locally

```bash
# test
pip install -r app/requirements.txt
cd app && pytest -v && cd ..

# build image
docker build -t devops-mini-app:1.0 .

# deploy (any Kubernetes cluster that can see the local image)
kubectl apply -f k8s/app.yaml
kubectl apply -f monitoring/prometheus.yaml
kubectl apply -f monitoring/grafana.yaml
```

| Service | URL (NodePort) |
|---------|----------------|
| App | http://localhost:30081 |
| Prometheus | http://localhost:30090 |
| Grafana | http://localhost:30030 |

App endpoints: `/`, `/tasks`, `/health`, `/metrics`.
