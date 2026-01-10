from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.user import User
from app.schemas.user import UserSignup, LoginRequest
from app.core.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/api/users")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/signup")
def signup(req: UserSignup, db: Session = Depends(get_db)):
    if db.query(User).filter(User.phone == req.phone).first():
        raise HTTPException(status_code=400, detail="이미 존재")

    user = User(
        phone=req.phone,
        password=hash_password(req.password),
        name=req.name,
        nickname=req.nickname
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"userId": user.id}

@router.post("/login")
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.phone == req.phone).first()
    if not user or not verify_password(req.password, user.password):
        raise HTTPException(status_code=401, detail="로그인 실패")

    token = create_access_token(user.id)
    return {"access_token": token}
