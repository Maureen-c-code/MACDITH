from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from . import models
from .schemas import AppointmentCreate, AppointmentRead, CourseRead

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="MACDITH API",
    description="API foundation for the MACDITH integrated digital health ecosystem.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500", "null"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "name": "MACDITH",
        "message": "Integrated Digital Health Ecosystem API",
        "status": "development",
        "divisions": ["MACDITH Care", "MACDITH Intelligence", "MACDITH Academy"],
    }


@app.get("/api/health")
def health_check():
    return {"status": "healthy", "service": "macdith-api"}


@app.post("/api/appointments", response_model=AppointmentRead, status_code=201)
def create_appointment(payload: AppointmentCreate, db: Session = Depends(get_db)):
    request = models.AppointmentRequest(**payload.model_dump())
    db.add(request)
    db.commit()
    db.refresh(request)
    return request


@app.get("/api/courses", response_model=list[CourseRead])
def list_courses(db: Session = Depends(get_db)):
    return db.query(models.Course).order_by(models.Course.id.asc()).all()


@app.get("/api/analytics/overview")
def analytics_overview():
    # Demonstration-only values. Replace with analysis of approved,
    # de-identified or synthetic datasets in the analytics milestone.
    return {
        "status": "demo",
        "message": "Analytics module foundation is ready for development.",
        "metrics": {
            "datasets_available": 0,
            "reports_generated": 0,
            "models_trained": 0
        }
    }
