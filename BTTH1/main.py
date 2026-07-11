from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import MenuItemCreate, MenuItemUpdate
from service import (
    s_create_menu_item,
    s_get_menu_items,
    s_get_menu_item,
    s_update_menu_item,
    s_delete_menu_item
)

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post("/menu-items")
def create_menu_item(
    menu_item: MenuItemCreate,
    db: Session = Depends(get_db)
):
    return s_create_menu_item(menu_item, db)


@app.get("/menu-items")
def get_menu_items(
    db: Session = Depends(get_db)
):
    return s_get_menu_items(db)


@app.get("/menu-items/{item_id}")
def get_menu_item(
    item_id: int,
    db: Session = Depends(get_db)
):
    return s_get_menu_item(item_id, db)


@app.put("/menu-items/{item_id}")
def update_menu_item(
    item_id: int,
    menu_item: MenuItemUpdate,
    db: Session = Depends(get_db)
):
    return s_update_menu_item(item_id, menu_item, db)


@app.delete("/menu-items/{item_id}")
def delete_menu_item(
    item_id: int,
    db: Session = Depends(get_db)
):
    return s_delete_menu_item(item_id, db)