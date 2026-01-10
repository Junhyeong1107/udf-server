from sqlalchemy import Column, BigInteger, Float, ForeignKey
from app.database.database import Base

class Location(Base):
    __tablename__ = "location"

    id = Column(BigInteger, primary_key=True)
    owner_id = Column(BigInteger, ForeignKey("owner.id"))
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
