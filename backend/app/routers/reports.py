from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app import models, schemas, database

router = APIRouter(prefix="/reports", tags=["reports"])

@router.get("/event/{event_id}", response_model=schemas.EventStats)
def event_stats(event_id: int, db: Session = Depends(database.get_db)):
    regs = db.query(models.Registration).filter_by(event_id=event_id).count()
    att = db.query(models.Attendance).join(models.Registration).filter(models.Registration.event_id==event_id).count()
    avg_rating = db.query(func.avg(models.Feedback.rating)).join(models.Registration).filter(models.Registration.event_id==event_id).scalar()
    pct = (att/regs*100) if regs > 0 else 0
    return schemas.EventStats(event_id=event_id, registrations=regs, attendance=att, attendance_pct=pct, avg_rating=avg_rating)
