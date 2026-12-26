# Self-Service Internal Developer Platform

Development teams lose days to manual infrastructure requests, inconsistent pipelines, and late security reviews, while the platform team is overloaded with repetitive tickets.

This project builds a self-service internal developer platform where a developer can create a new service in under 15 minutes and automatically receive a Git repository, CI/CD pipeline, isolated Kubernetes environment, autoscaling, monitoring, alerting, and documentation following enforced policies.


## Steps to Run the Sample API

```powershell
cd app
.\.venv\Scripts\Activate.ps1
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Open `http://localhost:8000/docs` or verify:

```powershell
curl.exe http://localhost:8000/healthz
```