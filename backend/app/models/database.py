from sqlalchemy import create_engine, Column, Integer, String, Text, Float, ForeignKey, DateTime, Enum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import enum
from ..core.config import settings

engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class UserRole(str, enum.Enum):
    STUDENT = "student"
    TEACHER = "teacher"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    role = Column(String, default=UserRole.STUDENT)
    
    essays = relationship("Essay", back_populates="student")

class Essay(Base):
    __tablename__ = "essays"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    topic = Column(String)
    content = Column(Text, nullable=False)
    student_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    student = relationship("User", back_populates="essays")
    grade = relationship("Grade", back_populates="essay", uselist=False)

class Grade(Base):
    __tablename__ = "grades"
    id = Column(Integer, primary_key=True, index=True)
    essay_id = Column(Integer, ForeignKey("essays.id"), unique=True)
    total_score = Column(Float)
    grammar_score = Column(Float)
    coherence_score = Column(Float)
    vocabulary_score = Column(Float)
    structure_score = Column(Float)
    relevance_score = Column(Float)
    feedback_strengths = Column(Text)
    feedback_weaknesses = Column(Text)
    feedback_suggestions = Column(Text)
    teacher_override_score = Column(Float, nullable=True)
    teacher_feedback = Column(Text, nullable=True)
    
    essay = relationship("Essay", back_populates="grade")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
