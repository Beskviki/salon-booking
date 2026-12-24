from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import select

from database import SessionLocal, Service

app = FastAPI(title="Salon Booking")


class ServiceCreate(BaseModel):
    name: str
    price: float
    duration_minutes: int


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/services")
def get_services():
    with SessionLocal() as session:
        return session.scalars(select(Service)).all()


@app.get("/services/{service_id}")
def get_service(service_id: int):
    with SessionLocal() as session:
        service = session.get(Service, service_id)
        if service is None:
            raise HTTPException(status_code=404, detail="Service not found")
        return service


@app.post("/services", status_code=201)
def create_service(data: ServiceCreate):
    with SessionLocal() as session:
        service = Service(**data.model_dump())
        session.add(service)
        session.commit()
        session.refresh(service)
        return service