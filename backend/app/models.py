from datetime import datetime
from sqlalchemy import String, Integer, Boolean, DateTime, ForeignKey, Text, Float
from sqlalchemy.orm import Mapped, mapped_column
from .database import Base
class User(Base):
    __tablename__="users"
    id: Mapped[int]=mapped_column(Integer,primary_key=True)
    full_name: Mapped[str]=mapped_column(String(150))
    email: Mapped[str]=mapped_column(String(200),unique=True,index=True)
    role: Mapped[str]=mapped_column(String(30),default="student")
    is_active: Mapped[bool]=mapped_column(Boolean,default=True)
class Exam(Base):
    __tablename__="exams"
    id: Mapped[int]=mapped_column(Integer,primary_key=True)
    title: Mapped[str]=mapped_column(String(200))
    duration_minutes: Mapped[int]=mapped_column(Integer,default=60)
    is_published: Mapped[bool]=mapped_column(Boolean,default=False)
class Question(Base):
    __tablename__="questions"
    id: Mapped[int]=mapped_column(Integer,primary_key=True)
    exam_id: Mapped[int]=mapped_column(ForeignKey("exams.id"))
    prompt: Mapped[str]=mapped_column(Text)
    option_a: Mapped[str|None]=mapped_column(Text,nullable=True)
    option_b: Mapped[str|None]=mapped_column(Text,nullable=True)
    option_c: Mapped[str|None]=mapped_column(Text,nullable=True)
    option_d: Mapped[str|None]=mapped_column(Text,nullable=True)
    correct_answer: Mapped[str|None]=mapped_column(String(1),nullable=True)
    points: Mapped[float]=mapped_column(Float,default=1.0)
class Attempt(Base):
    __tablename__="attempts"
    id: Mapped[int]=mapped_column(Integer,primary_key=True)
    exam_id: Mapped[int]=mapped_column(ForeignKey("exams.id"))
    student_id: Mapped[int]=mapped_column(ForeignKey("users.id"))
    started_at: Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
    submitted_at: Mapped[datetime|None]=mapped_column(DateTime,nullable=True)
    score: Mapped[float|None]=mapped_column(Float,nullable=True)
    status: Mapped[str]=mapped_column(String(30),default="in_progress")
class Answer(Base):
    __tablename__="answers"
    id: Mapped[int]=mapped_column(Integer,primary_key=True)
    attempt_id: Mapped[int]=mapped_column(ForeignKey("attempts.id"))
    question_id: Mapped[int]=mapped_column(ForeignKey("questions.id"))
    answer: Mapped[str]=mapped_column(Text)
class ProctorEvent(Base):
    __tablename__="proctor_events"
    id: Mapped[int]=mapped_column(Integer,primary_key=True)
    attempt_id: Mapped[int]=mapped_column(ForeignKey("attempts.id"))
    event_type: Mapped[str]=mapped_column(String(80))
    severity: Mapped[str]=mapped_column(String(20),default="low")
    risk_score: Mapped[int]=mapped_column(Integer,default=0)
    evidence_path: Mapped[str|None]=mapped_column(String(500),nullable=True)
    details: Mapped[str|None]=mapped_column(Text,nullable=True)
    created_at: Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
    reviewed: Mapped[bool]=mapped_column(Boolean,default=False)
