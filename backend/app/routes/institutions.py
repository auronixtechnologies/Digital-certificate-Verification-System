from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.certificate import Institution
from app.schemas.certificate import (
    InstitutionCreate,
    InstitutionUpdate,
    InstitutionResponse
)

router = APIRouter(prefix="/institutions", tags=["institutions"])


@router.post("", response_model=InstitutionResponse)
async def create_institution(
    institution_data: InstitutionCreate,
    db: Session = Depends(get_db)
):
    """Create a new institution"""
    # Check if institution already exists
    existing = db.query(Institution).filter(
        Institution.email == institution_data.email
    ).first()
    
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Institution with this email already exists"
        )
    
    db_institution = Institution(**institution_data.dict())
    db.add(db_institution)
    db.commit()
    db.refresh(db_institution)
    return db_institution


@router.get("", response_model=List[InstitutionResponse])
async def list_institutions(
    skip: int = 0,
    limit: int = 100,
    is_active: bool = None,
    db: Session = Depends(get_db)
):
    """List all institutions with optional filtering"""
    query = db.query(Institution)
    
    if is_active is not None:
        query = query.filter(Institution.is_active == is_active)
    
    institutions = query.offset(skip).limit(limit).all()
    return institutions


@router.get("/{institution_id}", response_model=InstitutionResponse)
async def get_institution(
    institution_id: int,
    db: Session = Depends(get_db)
):
    """Get institution by ID"""
    institution = db.query(Institution).filter(
        Institution.id == institution_id
    ).first()
    
    if not institution:
        raise HTTPException(status_code=404, detail="Institution not found")
    
    return institution


@router.put("/{institution_id}", response_model=InstitutionResponse)
async def update_institution(
    institution_id: int,
    institution_update: InstitutionUpdate,
    db: Session = Depends(get_db)
):
    """Update institution details"""
    db_institution = db.query(Institution).filter(
        Institution.id == institution_id
    ).first()
    
    if not db_institution:
        raise HTTPException(status_code=404, detail="Institution not found")
    
    update_data = institution_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_institution, key, value)
    
    db.add(db_institution)
    db.commit()
    db.refresh(db_institution)
    return db_institution


@router.delete("/{institution_id}")
async def delete_institution(
    institution_id: int,
    db: Session = Depends(get_db)
):
    """Delete an institution"""
    db_institution = db.query(Institution).filter(
        Institution.id == institution_id
    ).first()
    
    if not db_institution:
        raise HTTPException(status_code=404, detail="Institution not found")
    
    db.delete(db_institution)
    db.commit()
    return {"message": "Institution deleted successfully"}


@router.get("/{institution_id}/statistics", response_model=dict)
async def get_institution_statistics(
    institution_id: int,
    db: Session = Depends(get_db)
):
    """Get statistics for an institution"""
    from app.models.certificate import Certificate
    
    institution = db.query(Institution).filter(
        Institution.id == institution_id
    ).first()
    
    if not institution:
        raise HTTPException(status_code=404, detail="Institution not found")
    
    total_certificates = db.query(Certificate).filter(
        Certificate.institution_id == institution_id
    ).count()
    
    active_certificates = db.query(Certificate).filter(
        Certificate.institution_id == institution_id,
        Certificate.is_active == True
    ).count()
    
    return {
        "institution_id": institution_id,
        "institution_name": institution.name,
        "total_certificates": total_certificates,
        "active_certificates": active_certificates,
        "inactive_certificates": total_certificates - active_certificates
    }
