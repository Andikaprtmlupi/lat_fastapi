from sqlalchemy import Column, String, Integer
from database import Base

class Fakultas(Base):
    __tablename__ = "fakultas"

    id = Column(String(10), primary_key=True)
    nama = Column(String(100))

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True)
    password = Column(String(255))
    role = Column(String(20), default="user")