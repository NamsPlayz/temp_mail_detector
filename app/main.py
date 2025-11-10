from fastapi import FastAPI
from .routes import email_routes

app = FastAPI(
    title="Temp Mail Detector API",
    description="Detect disposable or temporary email addresses using domain lists, MX checks, and optional APIs.",
    version="1.0.0"
)

app.include_router(email_routes.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Temp Mail Detector Service is running!"}
