from sqlalchemy import Column, Integer, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

BaseModel = declarative_base()


class TimestampMixin:
    """Mixin to add created_at and updated_at timestamps"""
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class BaseTable(BaseModel, TimestampMixin):
    """Base class for all models with timestamps"""
    __abstract__ = True
    id = Column(Integer, primary_key=True, index=True)
