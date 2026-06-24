import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.investigation import Investigation
from app.schemas.investigation import InvestigationCreate
from app.dependencies.auth import verify_token

router = APIRouter(
    prefix="/api/v1/detective",
    tags=["Investigation"]
)

@router.post("/investigate")
def create_investigation(
    request: InvestigationCreate,
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):
    investigation = Investigation(
        investigation_id=f"INV-{uuid.uuid4()}",
        anomaly_description=request.anomaly_description,
        store_id=request.store_id,
        sku=request.sku,
        priority=request.priority,
        status="pending"
    )

    db.add(investigation)
    db.commit()

    return {
        "investigation_id": investigation.investigation_id,
        "status": "pending"
    }


@router.get("/investigation/{investigation_id}")
def get_investigation(
    investigation_id: str,
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):
    investigation = db.query(
        Investigation
    ).filter(
        Investigation.investigation_id == investigation_id
    ).first()

    if not investigation:
        return {"message": "Investigation not found"}

    return investigation


@router.get("/investigations")
def get_all_investigations(
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):
    return db.query(Investigation).all()