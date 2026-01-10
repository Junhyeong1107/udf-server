from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.location import Location
from app.schemas.location import LocationCreate
from app.core.security import decode_token 
from app.core.auth import get_current_owner_id

router = APIRouter(prefix="/api/locations")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def save_location(
    req: LocationCreate,
    owner_id: int = Depends(get_current_owner_id),
    db: Session = Depends(get_db)
):
    loc = Location(
        owner_id=owner_id,
        latitude=req.latitude,
        longitude=req.longitude
    )
    db.add(loc)
    db.commit()
    db.refresh(loc)

    return {"message": "위치 저장 완료"}