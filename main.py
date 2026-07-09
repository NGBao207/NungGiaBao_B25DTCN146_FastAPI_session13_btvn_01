from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import get_db, engine, Base
from schemas import MenuItemCreate, MenuItemUpdate
import user_service

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post("/menu-items")
def create_menu_item(menu: MenuItemCreate, db: Session = Depends(get_db)):
    return user_service.create_menu_item(db, menu)


@app.get("/menu-items")
def get_all_menu_items(db: Session = Depends(get_db)):
    return user_service.get_all_menu_items(db)


@app.get("/menu-items/{item_id}")
def get_menu_item(item_id: int, db: Session = Depends(get_db)):
    return user_service.get_menu_item(db, item_id)


@app.put("/menu-items/{item_id}")
def update_menu_item(item_id: int, menu: MenuItemUpdate, db: Session = Depends(get_db)):
    return user_service.update_menu_item(db, item_id, menu)


@app.delete("/menu-items/{item_id}")
def delete_menu_item(item_id: int, db: Session = Depends(get_db)):
    return user_service.delete_menu_item(db, item_id)