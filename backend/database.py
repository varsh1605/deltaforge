from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime

DATABASE_URL = "sqlite:///./career_compass.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class ResumeSubmission(Base):
    __tablename__ = "resume_submissions"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    job_description = Column(Text)
    match_score = Column(Integer)
    matched_skills = Column(Text)
    missing_skills = Column(Text)
    suggestions = Column(Text)
    uploaded_at = Column(DateTime, default=datetime.datetime.utcnow)

# Create the table
Base.metadata.create_all(bind=engine)
