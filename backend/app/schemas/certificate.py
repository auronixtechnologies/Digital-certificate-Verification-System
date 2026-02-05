from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date, datetime


# ============= INSTITUTION SCHEMAS =============

class InstitutionBase(BaseModel):
    name: str
    email: EmailStr
    description: Optional[str] = None
    website: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    registration_number: Optional[str] = None
    logo_url: Optional[str] = None


class InstitutionCreate(InstitutionBase):
    pass


class InstitutionUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    description: Optional[str] = None
    website: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    registration_number: Optional[str] = None
    logo_url: Optional[str] = None
    is_active: Optional[bool] = None


class InstitutionResponse(InstitutionBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============= RECIPIENT SCHEMAS =============

class RecipientBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    registration_number: Optional[str] = None
    roll_number: Optional[str] = None
    department: Optional[str] = None
    batch_year: Optional[int] = None
    date_of_birth: Optional[date] = None
    address: Optional[str] = None


class RecipientCreate(RecipientBase):
    certificate_id: int


class RecipientUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    registration_number: Optional[str] = None
    roll_number: Optional[str] = None
    department: Optional[str] = None
    batch_year: Optional[int] = None
    date_of_birth: Optional[date] = None
    address: Optional[str] = None


class RecipientResponse(RecipientBase):
    id: int
    certificate_id: int
    verification_token: Optional[str]
    is_verified: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============= VERIFICATION LOG SCHEMAS =============

class VerificationLogBase(BaseModel):
    verifier_ip: Optional[str] = None
    verifier_email: Optional[str] = None
    verification_method: str
    is_valid: bool = True
    details: Optional[str] = None


class VerificationLogResponse(VerificationLogBase):
    id: int
    certificate_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============= CERTIFICATE SCHEMAS =============

class CertificateBase(BaseModel):
    certificate_number: str
    title: str
    description: Optional[str] = None
    issue_date: date
    expiry_date: Optional[date] = None
    grade: Optional[str] = None
    score: Optional[str] = None
    course_name: Optional[str] = None
    course_code: Optional[str] = None
    duration: Optional[str] = None
    skills_covered: Optional[str] = None


class CertificateCreate(CertificateBase):
    institution_id: int


class CertificateUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    grade: Optional[str] = None
    score: Optional[str] = None
    skills_covered: Optional[str] = None
    is_active: Optional[bool] = None


class CertificateResponse(CertificateBase):
    id: int
    institution_id: int
    certificate_hash: str
    qr_code_url: Optional[str]
    is_expired: bool
    verification_count: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class CertificateDetailResponse(CertificateResponse):
    institution: Optional[InstitutionResponse] = None
    recipients: List[RecipientResponse] = []
    verification_logs: List[VerificationLogResponse] = []


# ============= VERIFICATION REQUEST SCHEMAS =============

class VerifyByCertificateNumber(BaseModel):
    certificate_number: str


class VerifyByHash(BaseModel):
    certificate_hash: str


class VerifyByQRCode(BaseModel):
    qr_code_data: str
