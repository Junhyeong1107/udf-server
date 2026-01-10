from pydantic import BaseModel, StringConstraints
from typing_extensions import Annotated

class OwnerSignup(BaseModel):
    phone: str
    password: Annotated[str, StringConstraints(min_length=8, max_length=64)]
    business_number: str

class LoginRequest(BaseModel):
    phone: str
    password: Annotated[str, StringConstraints(min_length=8, max_length=64)]
