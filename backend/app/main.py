# app/main.py
from fastapi import FastAPI, Request, Depends, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db, engine, Base
from app.models import Admin, Student, Event, Registration, Feedback, Attendance, College

# Create tables if not exist
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Templates directory
templates = Jinja2Templates(directory="app/templates")


# ---------------------------
# Home Page
# ---------------------------
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# ---------------------------
# Admins Page
# ---------------------------
@app.get("/admins", response_class=HTMLResponse)
def admins_page(request: Request, db: Session = Depends(get_db)):
    admins = db.query(Admin).all()
    return templates.TemplateResponse("admins.html", {"request": request, "admins": admins})


# ---------------------------
# Students Page
# ---------------------------
@app.get("/students", response_class=HTMLResponse)
def students_page(request: Request, db: Session = Depends(get_db)):
    students = db.query(Student).all()
    return templates.TemplateResponse("students.html", {"request": request, "students": students})


# ---------------------------
# Colleges Page
# ---------------------------
@app.get("/colleges", response_class=HTMLResponse)
def colleges_page(request: Request, db: Session = Depends(get_db)):
    colleges = db.query(College).all()
    return templates.TemplateResponse("colleges.html", {"request": request, "colleges": colleges})


# ---------------------------
# Events Page
# ---------------------------
@app.get("/events", response_class=HTMLResponse)
def events_page(request: Request, db: Session = Depends(get_db)):
    events = db.query(Event).all()
    return templates.TemplateResponse("events.html", {"request": request, "events": events})


# ---------------------------
# Create Event
# ---------------------------
@app.post("/create-event")
def create_event(
    title: str = Form(...),
    type: str = Form(...),
    starts_at: str = Form(...),
    ends_at: str = Form(...),
    venue: str = Form(None),
    capacity: int = Form(None),
    college_id: int = Form(None),
    admin_id: int = Form(None),
    db: Session = Depends(get_db)
):
    start_dt = datetime.fromisoformat(starts_at)
    end_dt = datetime.fromisoformat(ends_at)
    new_event = Event(
        title=title,
        type=type,
        starts_at=start_dt,
        ends_at=end_dt,
        venue=venue,
        capacity=capacity,
        college_id=college_id,
        admin_id=admin_id
    )
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return {"message": "Event created", "event_id": new_event.id}


# ---------------------------
# Registration Page
# ---------------------------
@app.get("/registrations", response_class=HTMLResponse)
def registrations_page(request: Request, db: Session = Depends(get_db)):
    registrations = db.query(Registration).all()
    return templates.TemplateResponse("registrations.html", {"request": request, "registrations": registrations})


# ---------------------------
# Submit Registration
# ---------------------------
@app.post("/register")
def register(
    student_id: int = Form(...),
    event_id: int = Form(...),
    db: Session = Depends(get_db)
):
    registration = Registration(student_id=student_id, event_id=event_id)
    db.add(registration)
    db.commit()
    db.refresh(registration)
    return {"message": "Registered successfully", "registration_id": registration.id}


# ---------------------------
# Attendance Page
# ---------------------------
@app.get("/attendance", response_class=HTMLResponse)
def attendance_page(request: Request, db: Session = Depends(get_db)):
    attendance_list = db.query(Attendance).all()
    return templates.TemplateResponse("attendance.html", {"request": request, "attendance_list": attendance_list})


# ---------------------------
# Add Attendance
# ---------------------------
@app.post("/add-attendance")
def add_attendance(
    student_id: int = Form(...),
    event_id: int = Form(...),
    status: str = Form(...),
    db: Session = Depends(get_db)
):
    attendance_record = Attendance(student_id=student_id, event_id=event_id, status=status)
    db.add(attendance_record)
    db.commit()
    db.refresh(attendance_record)
    return {"message": "Attendance added", "attendance_id": attendance_record.id}


# ---------------------------
# Feedback Page
# ---------------------------
@app.get("/feedback", response_class=HTMLResponse)
def feedback_page(request: Request, db: Session = Depends(get_db)):
    feedbacks = db.query(Feedback).all()
    return templates.TemplateResponse("feedback.html", {"request": request, "feedbacks": feedbacks})


# ---------------------------
# Submit Feedback
# ---------------------------
@app.post("/submit-feedback")
def submit_feedback(
    name: str = Form(...),
    email: str = Form(...),
    message: str = Form(...),
    db: Session = Depends(get_db)
):
    new_feedback = Feedback(name=name, email=email, message=message)
    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)
    return {"message": "Feedback submitted", "feedback_id": new_feedback.id}
