from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.profile import router as profile_router

app = FastAPI(
    title="EVABOT Employee Profile & Policy API",
    description=(
        "An enterprise API for employee profiles "
        "and policy information."
    ),
    version="1.0.0",
)

app.include_router(health_router, tags=["Health"])
app.include_router(profile_router, tags=["Employee Profile"])


@app.get("/")
def root():
    return {
        "message": "Welcome to EVABOT Employee Profile API",
        "documentation": "/docs",
    }