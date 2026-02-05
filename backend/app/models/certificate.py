from sqlalchemy import Column, String, Text, Integer, ForeignKey, Boolean, Date
from sqlalchemy.orm import relationship
from .base import BaseTable


class Institution(BaseTable):
    """Institution/Organization that issues certificates"""
    __tablename__ = "institutions"
    
    name = Column(String(255), nullable=False, unique=True, index=True)
    email = Column(String(255), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    website = Column(String(500), nullable=True)
    phone = Column(String(20), nullable=True)
    location = Column(String(500), nullable=True)
    registration_number = Column(String(100), nullable=True, unique=True)
    logo_url = Column(String(500), nullable=True)
    is_active = Column(Boolean, default=True)
    
    # Relationships
    certificates = relationship("Certificate", back_populates="institution", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Institution name={self.name}>"


class Certificate(BaseTable):
    """Digital Certificate"""
    __tablename__ = "certificates"
    
    certificate_number = Column(String(100), nullable=False, unique=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    institution_id = Column(Integer, ForeignKey("institutions.id"), nullable=False, index=True)
    certificate_hash = Column(String(255), nullable=False, unique=True)  # SHA256 hash for verification
    qr_code_url = Column(String(500), nullable=True)
    issue_date = Column(Date, nullable=False)
    expiry_date = Column(Date, nullable=True)
    is_expired = Column(Boolean, default=False)
    
    # Certificate details
    grade = Column(String(10), nullable=True)  # A, B, C, etc.
    score = Column(String(10), nullable=True)  # Percentage or points
    course_name = Column(String(255), nullable=True)
    course_code = Column(String(50), nullable=True)
    duration = Column(String(50), nullable=True)  # "6 months", "1 year", etc.
    skills_covered = Column(Text, nullable=True)  # JSON or comma-separated
    
    # Status
    verification_count = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    
    # Relationships
    institution = relationship("Institution", back_populates="certificates")
    recipients = relationship("Recipient", back_populates="certificate", cascade="all, delete-orphan")
    verification_logs = relationship("VerificationLog", back_populates="certificate", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Certificate number={self.certificate_number}>"


class Recipient(BaseTable):
    """Person receiving the certificate"""
    __tablename__ = "recipients"
    
    certificate_id = Column(Integer, ForeignKey("certificates.id"), nullable=False, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    phone = Column(String(20), nullable=True)
    
    # Recipient details
    registration_number = Column(String(100), nullable=True)
    roll_number = Column(String(50), nullable=True)
    department = Column(String(100), nullable=True)
    batch_year = Column(Integer, nullable=True)
    
    # Additional info
    date_of_birth = Column(Date, nullable=True)
    address = Column(Text, nullable=True)
    
    # Verification status
    verification_token = Column(String(255), nullable=True, unique=True)  # Token for recipient to verify
    is_verified = Column(Boolean, default=False)
    
    # Relationships
    certificate = relationship("Certificate", back_populates="recipients")
    
    def __repr__(self):
        return f"<Recipient name={self.first_name} {self.last_name}>"


class VerificationLog(BaseTable):
    """Audit trail for certificate verifications"""
    __tablename__ = "verification_logs"
    
    certificate_id = Column(Integer, ForeignKey("certificates.id"), nullable=False, index=True)
    verifier_ip = Column(String(50), nullable=True)
    verifier_email = Column(String(255), nullable=True)
    verification_method = Column(String(50), nullable=False)  # 'hash', 'qr_code', 'certificate_number', 'manual'
    is_valid = Column(Boolean, default=True)
    details = Column(Text, nullable=True)  # Additional verification details
    
    # Relationships
    certificate = relationship("Certificate", back_populates="verification_logs")
    
    def __repr__(self):
        return f"<VerificationLog certificate_id={self.certificate_id}>"
