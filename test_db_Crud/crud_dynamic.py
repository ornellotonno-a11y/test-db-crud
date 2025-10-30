from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Type, List
from pydantic import BaseModel
from database import get_db
from models import User
from auth import get_current_user

def create_crud_router(model: Type, schema_create: Type[BaseModel],
                       schema_update: Type[BaseModel], schema_out: Type[BaseModel],
                       prefix: str, owner_field: str = "owner_id"):
    router = APIRouter(prefix=prefix, tags=[prefix.strip("/")])

    @router.post("/", response_model=schema_out)
    def create_item(item: schema_create, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
        data = item.dict()
        if owner_field:
            data[owner_field] = current_user.id
        db_item = model(**data)
        db.add(db_item)
        db.commit()
        db.refresh(db_item)
        return db_item

    @router.get("/", response_model=List[schema_out])
    def read_items(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
        return db.query(model).all()

    @router.put("/{item_id}", response_model=schema_out)
    def update_item(item_id: int, item: schema_update, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
        db_item = db.query(model).filter(model.id == item_id).first()
        if not db_item:
            raise HTTPException(status_code=404, detail="Elemento non trovato")
        for key, value in item.dict(exclude_unset=True).items():
            setattr(db_item, key, value)
        db.commit()
        db.refresh(db_item)
        return db_item

    @router.delete("/{item_id}")
    def delete_item(item_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
        db_item = db.query(model).filter(model.id == item_id).first()
        if not db_item:
            raise HTTPException(status_code=404, detail="Elemento non trovato")
        db.delete(db_item)
        db.commit()
        return {"detail": "Elemento eliminato"}

    return router
