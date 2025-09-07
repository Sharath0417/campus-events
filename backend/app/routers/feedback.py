from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas, database

router = APIRouter(prefix="/feedback", tags=["feedback"])

@router.post("/", response_model=schemas.FeedbackOut)
def add_feedback(feedback: schemas.FeedbackCreate, db: Session = Depends(database.get_db)):
    obj = models.Feedback(**feedback.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj
