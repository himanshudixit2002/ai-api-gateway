import os
from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, BigInteger, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

DATABASE_URL = os.getenv("DB_URL", "postgresql://admin:adminpassword@localhost:5432/securitydb")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class ApiRequestLog(Base):
    __tablename__ = "api_requests"

    id = Column(Integer, primary_key=True, index=True)
    method = Column(String(10))
    uri = Column(String(255))
    ip_address = Column(String(50))
    body_size = Column(Integer)
    response_status = Column(Integer)
    duration_ms = Column(BigInteger)
    anomaly_score = Column(Float)
    is_anomaly = Column(Boolean)
    timestamp = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)
