from sqlalchemy import Column, BigInteger, String
from app.database.database import Base

class Owner(Base):
    __tablename__ = "owner"

    id = Column(BigInteger, primary_key=True)
    phone = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    business_number = Column(String, nullable=False)
