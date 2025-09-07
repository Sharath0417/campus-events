from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from app import models, schemas, database
import uuid

router = APIRouter(prefix="/events", tags=["events"])

# Create Event
@router.post("/", response_model=schemas.EventOut)
def create_event(event: schemas.EventCreate, db: Session = Depends(database.get_db)):
    db_event = models.Event(
        title=event.title,
        type=event.type,
        starts_at=event.starts_at,
        ends_at=event.ends_at,
        venue=event.venue,
        capacity=event.capacity,
        college_id=event.college_id
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

# Get all events
@router.get("/", response_model=list[schemas.EventOut])
def get_events(db: Session = Depends(database.get_db)):
    events = db.query(models.Event).all()
    return events

# Get single event
@router.get("/{event_id}", response_model=schemas.EventOut)
def get_event(event_id: int, db: Session = Depends(database.get_db)):
    event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    return event
