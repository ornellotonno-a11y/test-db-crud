from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db, Base, engine
from models import User, Impianto
from schemas import UserCreate, UserOut, ImpiantoCreate, ImpiantoUpdate, ImpiantoOut
from auth import hash_password, verify_password, create_access_token, get_current_user
from crud_dynamic import create_crud_router
from datetime import timedelta

Base.metadata.create_all(bind=engine)
app = FastAPI()

# CRUD dinamico per impianti
impianti_router = create_crud_router(Impianto, ImpiantoCreate, ImpiantoUpdate, ImpiantoOut, prefix="/impianti")
app.include_router(impianti_router)

# Registrazione utente
@app.post("/register", response_model=UserOut)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username già esistente")
    hashed_pw = hash_password(user.password)
    new_user = User(username=user.username, email=user.email, hashed_password=hashed_pw)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# Login
@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenziali non valide")
    access_token = create_access_token({"sub": str(user.id)})
    return {"access_token": access_token, "token_type": "bearer"}
