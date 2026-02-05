from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List
import hashlib
import qrcode
from io import BytesIO
import base64
from datetime import date, datetime

from app.database import get_db
from app.models.certificate import Certificate, Institution, VerificationLog, Recipient
from app.schemas.certificate import (
    CertificateCreate,
    CertificateUpdate,
    CertificateResponse,
    CertificateDetailResponse,
    VerifyByCertificateNumber,
    VerifyByHash,
    VerificationLogResponse
)

router = APIRouter(prefix="/certificates", tags=["certificates"])


def generate_certificate_hash(certificate_number: str, institution_id: int):
    """Generate SHA256 hash for certificate"""
    data = f"{certificate_number}:{institution_id}:{datetime.utcnow().isoformat()}"
    return hashlib.sha256(data.encode()).hexdigest()


def generate_qr_code(certificate_data: str):
    """Generate QR code as base64 image"""
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(certificate_data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convert to base64
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    return f"data:image/png;base64,{img_str}"


@router.post("", response_model=CertificateResponse)
async def create_certificate(
    cert_data: CertificateCreate,
    db: Session = Depends(get_db)
):
    """Create a new certificate"""
    # Verify institution exists
    institution = db.query(Institution).filter(
        Institution.id == cert_data.institution_id
    ).first()
    
    if not institution:
        raise HTTPException(status_code=404, detail="Institution not found")
    
    # Check if certificate number already exists
    existing = db.query(Certificate).filter(
        Certificate.certificate_number == cert_data.certificate_number
    ).first()
    
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Certificate with this number already exists"
        )
    
    # Generate certificate hash
    cert_hash = generate_certificate_hash(
        cert_data.certificate_number,
        cert_data.institution_id
    )
    
    # Generate QR code
    qr_data = f"CERT:{cert_data.certificate_number}:{cert_hash}"
    qr_code = generate_qr_code(qr_data)
    
    # Check if certificate is expired
    is_expired = False
    if cert_data.expiry_date:
        is_expired = cert_data.expiry_date < date.today()
    
    db_certificate = Certificate(
        **cert_data.dict(),
        certificate_hash=cert_hash,
        qr_code_url=qr_code,
        is_expired=is_expired
    )
    
    db.add(db_certificate)
    db.commit()
    db.refresh(db_certificate)
    return db_certificate


@router.get("", response_model=List[CertificateResponse])
async def list_certificates(
    skip: int = 0,
    limit: int = 100,
    institution_id: int = None,
    is_active: bool = None,
    is_expired: bool = None,
    db: Session = Depends(get_db)
):
    """List all certificates with optional filtering"""
    query = db.query(Certificate)
    
    if institution_id:
        query = query.filter(Certificate.institution_id == institution_id)
    
    if is_active is not None:
        query = query.filter(Certificate.is_active == is_active)
    
    if is_expired is not None:
        query = query.filter(Certificate.is_expired == is_expired)
    
    certificates = query.offset(skip).limit(limit).all()
    return certificates


@router.get("/{certificate_id}", response_model=CertificateDetailResponse)
async def get_certificate(
    certificate_id: int,
    db: Session = Depends(get_db)
):
    """Get certificate details by ID"""
    certificate = db.query(Certificate).filter(
        Certificate.id == certificate_id
    ).first()
    
    if not certificate:
        raise HTTPException(status_code=404, detail="Certificate not found")
    
    return certificate


@router.put("/{certificate_id}", response_model=CertificateResponse)
async def update_certificate(
    certificate_id: int,
    cert_update: CertificateUpdate,
    db: Session = Depends(get_db)
):
    """Update certificate details"""
    db_certificate = db.query(Certificate).filter(
        Certificate.id == certificate_id
    ).first()
    
    if not db_certificate:
        raise HTTPException(status_code=404, detail="Certificate not found")
    
    update_data = cert_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_certificate, key, value)
    
    db.add(db_certificate)
    db.commit()
    db.refresh(db_certificate)
    return db_certificate


@router.delete("/{certificate_id}")
async def delete_certificate(
    certificate_id: int,
    db: Session = Depends(get_db)
):
    """Delete a certificate"""
    db_certificate = db.query(Certificate).filter(
        Certificate.id == certificate_id
    ).first()
    
    if not db_certificate:
        raise HTTPException(status_code=404, detail="Certificate not found")
    
    db.delete(db_certificate)
    db.commit()
    return {"message": "Certificate deleted successfully"}


# ============= VERIFICATION ENDPOINTS =============

@router.post("/verify/by-certificate-number")
async def verify_by_certificate_number(
    verify_data: VerifyByCertificateNumber,
    request: Request,
    db: Session = Depends(get_db)
):
    """Verify certificate by certificate number"""
    certificate = db.query(Certificate).filter(
        Certificate.certificate_number == verify_data.certificate_number
    ).first()
    
    if not certificate:
        raise HTTPException(status_code=404, detail="Certificate not found")
    
    # Log verification
    verification_log = VerificationLog(
        certificate_id=certificate.id,
        verifier_ip=request.client.host if request.client else "unknown",
        verification_method="certificate_number",
        is_valid=certificate.is_active and not certificate.is_expired
    )
    
    # Increment verification count
    certificate.verification_count += 1
    
    db.add(verification_log)
    db.add(certificate)
    db.commit()
    
    return {
        "is_valid": verification_log.is_valid,
        "certificate": {
            "id": certificate.id,
            "certificate_number": certificate.certificate_number,
            "title": certificate.title,
            "issue_date": certificate.issue_date,
            "expiry_date": certificate.expiry_date,
            "is_expired": certificate.is_expired,
            "is_active": certificate.is_active,
            "verification_count": certificate.verification_count
        },
        "verification_method": "certificate_number",
        "verified_at": verification_log.created_at
    }


@router.post("/verify/by-hash")
async def verify_by_hash(
    verify_data: VerifyByHash,
    request: Request,
    db: Session = Depends(get_db)
):
    """Verify certificate by hash"""
    certificate = db.query(Certificate).filter(
        Certificate.certificate_hash == verify_data.certificate_hash
    ).first()
    
    if not certificate:
        raise HTTPException(status_code=404, detail="Invalid certificate hash")
    
    # Log verification
    verification_log = VerificationLog(
        certificate_id=certificate.id,
        verifier_ip=request.client.host if request.client else "unknown",
        verification_method="hash",
        is_valid=certificate.is_active and not certificate.is_expired
    )
    
    certificate.verification_count += 1
    
    db.add(verification_log)
    db.add(certificate)
    db.commit()
    
    return {
        "is_valid": verification_log.is_valid,
        "certificate": {
            "id": certificate.id,
            "certificate_number": certificate.certificate_number,
            "title": certificate.title,
            "issue_date": certificate.issue_date,
            "expiry_date": certificate.expiry_date,
            "is_expired": certificate.is_expired,
            "verification_count": certificate.verification_count
        },
        "verification_method": "hash",
        "verified_at": verification_log.created_at
    }


@router.get("/{certificate_id}/verification-logs", response_model=List[VerificationLogResponse])
async def get_verification_logs(
    certificate_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get verification logs for a certificate"""
    certificate = db.query(Certificate).filter(
        Certificate.id == certificate_id
    ).first()
    
    if not certificate:
        raise HTTPException(status_code=404, detail="Certificate not found")
    
    logs = db.query(VerificationLog).filter(
        VerificationLog.certificate_id == certificate_id
    ).offset(skip).limit(limit).all()
    
    return logs


@router.get("/{certificate_id}/statistics", response_model=dict)
async def get_certificate_statistics(
    certificate_id: int,
    db: Session = Depends(get_db)
):
    """Get statistics for a certificate"""
    certificate = db.query(Certificate).filter(
        Certificate.id == certificate_id
    ).first()
    
    if not certificate:
        raise HTTPException(status_code=404, detail="Certificate not found")
    
    total_recipients = db.query(Recipient).filter(
        Recipient.certificate_id == certificate_id
    ).count()
    
    verified_recipients = db.query(Recipient).filter(
        Recipient.certificate_id == certificate_id,
        Recipient.is_verified == True
    ).count()
    
    return {
        "certificate_id": certificate_id,
        "certificate_number": certificate.certificate_number,
        "verification_count": certificate.verification_count,
        "total_recipients": total_recipients,
        "verified_recipients": verified_recipients,
        "is_active": certificate.is_active,
        "is_expired": certificate.is_expired
    }
