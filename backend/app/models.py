# app/models.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime

# Admin
class Admin(Base):
    __tablename__ = "admins"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    events = relationship("Event", back_populates="admin")

# Student
class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    college_id = Column(Integer, ForeignKey("colleges.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

    registrations = relationship("Registration", back_populates="student")
    attendance = relationship("Attendance", back_populates="student")

# College
class College(Base):
    __tablename__ = "colleges"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    location = Column(String, nullable=True)

    students = relationship("Student", backref="college")
    events = relationship("Event", backref="college")

# Event
class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    type = Column(String, nullable=False)
    starts_at = Column(DateTime, nullable=False)
    ends_at = Column(DateTime, nullable=False)
    venue = Column(String, nullable=True)
    capacity = Column(Integer, nullable=True)
    college_id = Column(Integer, ForeignKey("colleges.id"), nullable=True)
    admin_id = Column(Integer, ForeignKey("admins.id"), nullable=True)

    admin = relationship("Admin", back_populates="events")
    registrations = relationship("Registration", back_populates="event")
    attendance = relationship("Attendance", back_populates="event")

# Registration
class Registration(Base):
    __tablename__ = "registrations"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    event_id = Column(Integer, ForeignKey("events.id"))

    student = relationship("Student", back_populates="registrations")
    event = relationship("Event", back_populates="registrations")

# Attendance
class Attendance(Base):
    __tablename__ = "attendance"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    event_id = Column(Integer, ForeignKey("events.id"))
    status = Column(String, nullable=False)

    student = relationship("Student", back_populates="attendance")
    event = relationship("Event", back_populates="attendance")

# Feedback
class Feedback(Base):
    __tablename__ = "feedback"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    message = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
