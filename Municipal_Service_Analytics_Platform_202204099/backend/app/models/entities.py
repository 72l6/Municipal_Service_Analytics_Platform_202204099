from sqlalchemy import Column, Integer, BigInteger, String, Boolean, DateTime, ForeignKey
from app.core.database import Base

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    department_code = Column(String(32), unique=True, nullable=False)
    department_name = Column(String(150), nullable=False)

class ServiceRequest(Base):
    __tablename__ = "service_requests"
    id = Column(BigInteger, primary_key=True, index=True)
    request_reference_id = Column(String(64), unique=True, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    category_id = Column(Integer, nullable=False)
    status = Column(String(32), nullable=False)
    sla_breached = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False)
    resolved_at = Column(DateTime(timezone=True), nullable=True)
