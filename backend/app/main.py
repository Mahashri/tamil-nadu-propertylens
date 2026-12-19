from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.services.csv_service import ensure_file
from app.routers import properties, analytics, quality, io, prediction

app = FastAPI(title="Tamil Nadu PropertyLens API", version="1.0.0",
              description="CSV-first property listings, validation, analytics and ML prediction API.")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True, allow_methods=["*"], allow_headers=["*"]
)
app.include_router(properties.router)
app.include_router(analytics.router)
app.include_router(quality.router)
app.include_router(io.router)
app.include_router(prediction.router)

@app.on_event("startup")
def startup():
    ensure_file()

@app.get("/api/health")
def health():
    return {"status": "ok", "application": "Tamil Nadu PropertyLens"}
