from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from app import models, schemas, database
import uuid

router = APIRouter(prefix="/registrations", tags=["registrations"])

# Register a student to an event
@router.post("/", response_model=schemas.RegistrationOut)
def create_registration(reg: schemas.RegistrationCreate, db: Session = Depends(database.get_db)):
    # Check if student exists
    student = db.query(models.Student).filter(models.Student.id == reg.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Check if event exists
    event = db.query(models.Event).filter(models.Event.id == reg.event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    # Generate unique token for registration
    token = str(uuid.uuid4())

    db_reg = models.Registration(
        student_id=reg.student_id,
        event_id=reg.event_id,
        token=token
    )
    db.add(db_reg)
    db.commit()
    db.refresh(db_reg)
    return db_reg

# Get all registrations
@router.get("/", response_model=list[schemas.RegistrationOut])
def get_registrations(db: Session = Depends(database.get_db)):
    regs = db.query(models.Registration).all()
    return regs

# Get registration by token
@router.get("/{token}", response_model=schemas.RegistrationOut)
def get_registration(token: str, db: Session = Depends(database.get_db)):
    reg = db.query(models.Registration).filter(models.Registration.token == token).first()
    if not reg:
        raise HTTPException(status_code=404, detail="Registration not found")
    return reg
