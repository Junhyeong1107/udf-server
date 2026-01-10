from pydantic import BaseModel

class UserSignup(BaseModel):
    phone: str
    password: str
    name: str
    nickname: str

class LoginRequest(BaseModel):
    phone: str
    password: str
