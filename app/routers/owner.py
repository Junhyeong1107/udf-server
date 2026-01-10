from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.owner import Owner
from app.schemas.owner import OwnerSignup, LoginRequest
from app.core.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/api/owners")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/signup")
def signup(req: OwnerSignup, db: Session = Depends(get_db)):
    if db.query(Owner).filter(Owner.phone == req.phone).first():
        raise HTTPException(status_code=400, detail="이미 존재")

    owner = Owner(
        phone=req.phone,
        password=hash_password(req.password),
        business_number=req.business_number
    )
    db.add(owner)
    db.commit()
    db.refresh(owner)
    return {"ownerId": owner.id}

@router.post("/login")
def login(req: LoginRequest, db: Session = Depends(get_db)):
    owner = db.query(Owner).filter(Owner.phone == req.phone).first()
    if not owner or not verify_password(req.password, owner.password):
        raise HTTPException(status_code=401, detail="로그인 실패")

    token = create_access_token(owner.id)
    return {"access_token": token}
