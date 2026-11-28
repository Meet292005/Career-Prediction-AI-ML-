import os
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# ===== Database Setup =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'career_data.db')}"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

Base = declarative_base()

# ===== Model Schema =====
class UserRecord(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    age = Column(Integer)
    programming = Column(String)
    math = Column(String)
    communication = Column(String)
    creativity = Column(String)
    interests = Column(String)
    study_hours = Column(Integer)
    predicted_career = Column(String)
    probability_json = Column(String)

# Create Tables
Base.metadata.create_all(bind=engine)

# Session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
