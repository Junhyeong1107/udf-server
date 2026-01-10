from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.location import Location
from app.schemas.location import LocationCreate
from app.core.security import decode_token

router = APIRouter(prefix="/api/locations")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("")
def save_location(
    req: LocationCreate,
    authorization: str = Header(...),
    db: Session = Depends(get_db)
):
    token = authorization.replace("Bearer ", "")
    payload = decode_token(token)
    owner_id = payload["sub"]

    loc = Location(
        owner_id=owner_id,
        latitude=req.latitude,
        longitude=req.longitude
    )
    db.add(loc)
    db.commit()

    return {"message": "위치 저장 완료"}
