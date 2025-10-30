from sqlalchemy import Column, Integer, String, ForeignKey, TIMESTAMP, func
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(String(10), default=True)
    impianti = relationship("Impianto", back_populates="owner")

class Impianto(Base):
    __tablename__ = "impianti"
    id = Column(Integer, primary_key=True)
    nome = Column(String(100), nullable=False)
    ubicazione = Column(String(150))
    tipologia = Column(String(50))
    stato = Column(String(20), default="attivo")
    owner_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    owner = relationship("User", back_populates="impianti")
