from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
import secrets
from app import models, schemas, database

router = APIRouter(prefix="/registrations", tags=["registrations"])

# Register a student for an event
@router.post("/", response_model=schemas.RegistrationOut)
def register_student(reg: schemas.RegistrationCreate, db: Session = Depends(database.get_db)):
    # Check if student exists
    student = db.query(models.Student).filter_by(id=reg.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Check if event exists
    event = db.query(models.Event).filter_by(id=reg.event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    # Check if already registered
    existing = db.query(models.Registration).filter_by(student_id=reg.student_id, event_id=reg.event_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Student already registered for this event")

    # Generate a unique token
    token = secrets.token_hex(8)

    new_registration = models.Registration(
        student_id=reg.student_id,
        event_id=reg.event_id,
        token=token,
        created_at=datetime.utcnow()
    )

    db.add(new_registration)
    db.commit()
    db.refresh(new_registration)
    return new_registration
