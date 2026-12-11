# CI/CD Final Project

**Project name:** ci-cd-final-project

A small Flask REST service (a counter API) used to demonstrate a complete
CI/CD flow:

- **GitHub Actions** CI workflow: lint with flake8, run unit tests with nose
- **Tekton / OpenShift Pipelines** CD pipeline: cleanup, git-clone, flake8, nose, buildah, deploy

## Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | Service name and version |
| GET | `/health` | Health check |
| GET | `/counters` | List all counters |
| POST | `/counters/<name>` | Create a counter |
| GET | `/counters/<name>` | Read a counter |
| PUT | `/counters/<name>` | Increment a counter |
| DELETE | `/counters/<name>` | Delete a counter |

## Run locally

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
gunicorn --bind=0.0.0.0:8000 service:app
```

## Test locally

```bash
flake8 service --count --max-complexity=10 --max-line-length=127 --statistics
nosetests
```

## Repository layout

```
.github/workflows/workflow.yml   GitHub Actions CI workflow
.tekton/tasks.yml                Tekton tasks (cleanup, nose)
.tekton/pipeline.yml             Tekton pipeline
.tekton/pvc.yml                  PersistentVolumeClaim for the pipeline workspace
service/                         Application code
tests/                           Unit tests
Dockerfile                       Container image definition
```
