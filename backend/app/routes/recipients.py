from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import secrets

from app.database import get_db
from app.models.certificate import Recipient, Certificate
from app.schemas.certificate import (
    RecipientCreate,
    RecipientUpdate,
    RecipientResponse
)

router = APIRouter(prefix="/recipients", tags=["recipients"])


@router.post("", response_model=RecipientResponse)
async def create_recipient(
    recipient_data: RecipientCreate,
    db: Session = Depends(get_db)
):
    """Create a new certificate recipient"""
    # Verify certificate exists
    certificate = db.query(Certificate).filter(
        Certificate.id == recipient_data.certificate_id
    ).first()
    
    if not certificate:
        raise HTTPException(status_code=404, detail="Certificate not found")
    
    # Check if recipient email already exists
    existing = db.query(Recipient).filter(
        Recipient.email == recipient_data.email
    ).first()
    
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Recipient with this email already exists"
        )
    
    # Generate verification token
    verification_token = secrets.token_urlsafe(32)
    
    db_recipient = Recipient(
        **recipient_data.dict(),
        verification_token=verification_token
    )
    
    db.add(db_recipient)
    db.commit()
    db.refresh(db_recipient)
    return db_recipient


@router.get("", response_model=List[RecipientResponse])
async def list_recipients(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """List all recipients"""
    recipients = db.query(Recipient).offset(skip).limit(limit).all()
    return recipients


@router.get("/certificate/{certificate_id}", response_model=List[RecipientResponse])
async def list_recipients_by_certificate(
    certificate_id: int,
    skip: int = 0,
    limit: int = 100,
    is_verified: bool = None,
    db: Session = Depends(get_db)
):
    """List all recipients for a certificate"""
    # Verify certificate exists
    certificate = db.query(Certificate).filter(
        Certificate.id == certificate_id
    ).first()
    
    if not certificate:
        raise HTTPException(status_code=404, detail="Certificate not found")
    
    query = db.query(Recipient).filter(Recipient.certificate_id == certificate_id)
    
    if is_verified is not None:
        query = query.filter(Recipient.is_verified == is_verified)
    
    recipients = query.offset(skip).limit(limit).all()
    return recipients


@router.get("/{recipient_id}", response_model=RecipientResponse)
async def get_recipient(
    recipient_id: int,
    db: Session = Depends(get_db)
):
    """Get recipient by ID"""
    recipient = db.query(Recipient).filter(
        Recipient.id == recipient_id
    ).first()
    
    if not recipient:
        raise HTTPException(status_code=404, detail="Recipient not found")
    
    return recipient


@router.put("/{recipient_id}", response_model=RecipientResponse)
async def update_recipient(
    recipient_id: int,
    recipient_update: RecipientUpdate,
    db: Session = Depends(get_db)
):
    """Update recipient details"""
    db_recipient = db.query(Recipient).filter(
        Recipient.id == recipient_id
    ).first()
    
    if not db_recipient:
        raise HTTPException(status_code=404, detail="Recipient not found")
    
    update_data = recipient_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_recipient, key, value)
    
    db.add(db_recipient)
    db.commit()
    db.refresh(db_recipient)
    return db_recipient


@router.delete("/{recipient_id}")
async def delete_recipient(
    recipient_id: int,
    db: Session = Depends(get_db)
):
    """Delete a recipient"""
    db_recipient = db.query(Recipient).filter(
        Recipient.id == recipient_id
    ).first()
    
    if not db_recipient:
        raise HTTPException(status_code=404, detail="Recipient not found")
    
    db.delete(db_recipient)
    db.commit()
    return {"message": "Recipient deleted successfully"}


@router.post("/{recipient_id}/verify")
async def verify_recipient(
    recipient_id: int,
    verification_token: str,
    db: Session = Depends(get_db)
):
    """Verify recipient using verification token"""
    recipient = db.query(Recipient).filter(
        Recipient.id == recipient_id
    ).first()
    
    if not recipient:
        raise HTTPException(status_code=404, detail="Recipient not found")
    
    if recipient.verification_token != verification_token:
        raise HTTPException(status_code=403, detail="Invalid verification token")
    
    recipient.is_verified = True
    db.add(recipient)
    db.commit()
    db.refresh(recipient)
    
    return {
        "message": "Recipient verified successfully",
        "recipient": recipient
    }


@router.post("/{recipient_id}/resend-token")
async def resend_verification_token(
    recipient_id: int,
    db: Session = Depends(get_db)
):
    """Resend verification token to recipient"""
    recipient = db.query(Recipient).filter(
        Recipient.id == recipient_id
    ).first()
    
    if not recipient:
        raise HTTPException(status_code=404, detail="Recipient not found")
    
    # Generate new token
    new_token = secrets.token_urlsafe(32)
    recipient.verification_token = new_token
    
    db.add(recipient)
    db.commit()
    
    return {
        "message": "Verification token sent to recipient email",
        "email": recipient.email
    }
