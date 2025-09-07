from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class CollegeCreate(BaseModel):
    name: str

class CollegeOut(BaseModel):
    id: int
    name: str
    class Config:
        from_attributes = True

class StudentCreate(BaseModel):
    college_id: int
    name: str
    email: str
    roll_no: str
    branch: Optional[str] = None
    year: Optional[str] = None

class StudentOut(BaseModel):
    id: int
    college_id: int
    name: str
    email: str
    roll_no: str
    branch: Optional[str]
    year: Optional[str]
    class Config:
        from_attributes = True

class EventCreate(BaseModel):
    college_id: int
    title: str
    type: str
    starts_at: datetime
    ends_at: datetime
    venue: Optional[str] = None
    capacity: Optional[int] = None

class EventOut(BaseModel):
    id: int
    college_id: int
    title: str
    type: str
    starts_at: datetime
    ends_at: datetime
    venue: Optional[str]
    capacity: Optional[int]
    class Config:
        from_attributes = True

class RegistrationCreate(BaseModel):
    student_id: int
    event_id: int

class RegistrationOut(BaseModel):
    id: int
    student_id: int
    event_id: int
    token: str
    created_at: datetime
    class Config:
        from_attributes = True

class CheckInRequest(BaseModel):
    token: str

class FeedbackCreate(BaseModel):
    registration_id: int
    rating: int = Field(ge=1, le=5)
    comment: Optional[str] = None

class FeedbackOut(BaseModel):
    id: int
    registration_id: int
    rating: int
    comment: Optional[str]
    created_at: datetime
    class Config:
        from_attributes = True

class EventStats(BaseModel):
    event_id: int
    registrations: int
    attendance: int
    attendance_pct: float
    avg_rating: float | None
