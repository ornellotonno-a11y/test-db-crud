from pydantic import BaseModel
from typing import Optional

class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int
    class Config:
        orm_mode = True

class ImpiantoBase(BaseModel):
    nome: str
    ubicazione: Optional[str]
    tipologia: Optional[str]
    stato: Optional[str] = "attivo"

class ImpiantoCreate(ImpiantoBase): pass
class ImpiantoUpdate(ImpiantoBase): pass
class ImpiantoOut(ImpiantoBase):
    id: int
    owner_id: int
    created_at: str
    updated_at: str
    class Config:
        orm_mode = True
