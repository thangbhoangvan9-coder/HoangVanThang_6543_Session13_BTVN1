from fastapi import HTTPException, status
from models import MenuItem
from datetime import datetime


def response(status_code, message, error, data, path):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": str(datetime.now())
    }



def s_create_menu_item(menu_item, db):

    check = db.query(MenuItem).filter(
        MenuItem.dish_code == menu_item.dish_code
    ).first()

    if check:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Dish code already exists"
        )

    try:
        new_item = MenuItem(
            dish_code=menu_item.dish_code,
            dish_name=menu_item.dish_name,
            calorie_count=menu_item.calorie_count,
            price=menu_item.price,
            status=menu_item.status
        )

        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return response(
            201,
            "Thêm món ăn thành công",
            None,
            new_item,
            "/menu-items"
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database Error"
        )



def s_get_menu_items(db):
    items = db.query(MenuItem).all()
    return response(200, "Lấy danh sách thành công", None, items, "/menu-items")


def s_get_menu_item(item_id, db):

    item = db.query(MenuItem).filter(
        MenuItem.id == item_id
    ).first()

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    return response(
        200,
        "Lấy thông tin thành công",
        None,
        item,
        f"/menu-items/{item_id}"
    )



def s_update_menu_item(item_id, menu_item, db):

    item = db.query(MenuItem).filter(
        MenuItem.id == item_id
    ).first()

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    try:
        update_data = menu_item.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(item, key, value)

        db.commit()
        db.refresh(item)

        return response(
            200,
            "Cập nhật món ăn thành công",
            None,
            item,
            f"/menu-items/{item_id}"
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database Error"
        )



def s_delete_menu_item(item_id, db):

    item = db.query(MenuItem).filter(
        MenuItem.id == item_id
    ).first()

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    try:
        db.delete(item)
        db.commit()

        return response(
            200,
            "Xóa món ăn thành công",
            None,
            None,
            f"/menu-items/{item_id}"
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database Error"
        )