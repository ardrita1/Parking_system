from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.sql import func
from database import Base

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    targa = Column(String(20), unique=True, nullable=False)
    created_at = Column(DateTime, default=func.now())


class VehicleLocation(Base):
    __tablename__ = "vehicle_locations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    targa = Column(String(20), nullable=False)
    camera_id = Column(Integer, nullable=False)
    camera_type = Column(Enum("hyrje_specifike", "dalje_specifike", "normale"), nullable=False)
    lokacioni = Column(String(100))
    created_at = Column(DateTime, default=func.now())