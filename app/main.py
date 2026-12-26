from fastapi import FastAPI

app = FastAPI(
    title="IDP Sample API",
    description="Day 1 baseline service for the internal developer platform.",
    version="0.1.0",
)


@app.get("/", tags=["service"])
def read_root() -> dict[str, str]:
    return {"service": "idp-sample-api", "status": "ok"}


@app.get("/healthz", tags=["health"])
def health() -> dict[str, str]:
    return {"status": "healthy"}


@app.get("/readyz", tags=["health"])
def readiness() -> dict[str, str]:
    return {"status": "ready"}