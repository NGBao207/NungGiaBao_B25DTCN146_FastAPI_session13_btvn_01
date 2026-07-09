from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import MenuItem


def create_menu_item(db: Session, menu):

    existed = db.query(MenuItem).filter(MenuItem.dish_code == menu.dish_code).first()
    if existed:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST, detail= "Dish code already exists")

    item = MenuItem(**menu.model_dump())

    db.add(item)
    db.commit()
    db.refresh(item)

    return item


def get_all_menu_items(db: Session):
    return db.query(MenuItem).all()


def get_menu_item(db: Session, item_id: int):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail= "Menu item not found")

    return item


def update_menu_item(db: Session, item_id: int, menu):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail= "Menu item not found")

    data = menu.model_dump(exclude_unset=True)

    if "dish_code" in data:
        existed = db.query(MenuItem).filter(MenuItem.dish_code == data["dish_code"],MenuItem.id != item_id).first()

        if existed:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail= "Dish code already exists")

    for key, value in data.items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)

    return item


def delete_menu_item(db: Session, item_id: int):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "Menu item not found")

    db.delete(item)
    db.commit()