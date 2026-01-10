from sqlalchemy import Column, BigInteger, String
from app.database.database import Base

class User(Base):
    __tablename__ = "user"

    id = Column(BigInteger, primary_key=True)
    phone = Column(String)
    password = Column(String)
    name = Column(String)
    nickname = Column(String)
