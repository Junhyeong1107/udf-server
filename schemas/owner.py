from pydantic import BaseModel

class OwnerSignup(BaseModel):
    phone: str
    password: str
    business_number: str

class LoginRequest(BaseModel):
    phone: str
    password: str
