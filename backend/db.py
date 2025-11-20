from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from typing import Optional

from config import settings

Base = declarative_base()


class OptimizationJobDB(Base):
    """Database model for optimization jobs."""
    __tablename__ = "optimization_jobs"
    
    id = Column(String, primary_key=True)
    status = Column(String, nullable=False)  # pending, running, succeeded, failed
    ln_invoice = Column(Text)
    amount_sats = Column(Integer)
    source_node = Column(String)
    target_node = Column(String)
    bsc_tx_hash = Column(String)
    route = Column(JSON)  # List of node IDs
    total_fee_sats = Column(Integer, nullable=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class BlockDB(Base):
    """Database model for blockchain blocks."""
    __tablename__ = "blocks"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    index = Column(Integer, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    transactions = Column(JSON, nullable=False)  # List of transaction dicts
    prev_hash = Column(String, nullable=False)
    nonce = Column(Integer, nullable=False)
    hash = Column(String, nullable=False, unique=True)


# Create engine and session
engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """Initialize database tables."""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Get database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
