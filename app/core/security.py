import os, jwt
from datetime import datetime, timedelta
from passlib.context import CryptContext



SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM = "HS256"
print(">>> SECRET_KEY =", SECRET_KEY)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(pw: str) -> str:
    return pwd_context.hash(pw)

def verify_password(pw: str, hashed: str) -> bool:
    return pwd_context.verify(pw, hashed)

def create_access_token(subject_id: int):
    payload = {
        "sub": str(subject_id),  # ✅ 문자열로 변환
        "exp": datetime.utcnow() + timedelta(days=7)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str):
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
