from sqlalchemy.orm import Session

from app.models.lost_item import LostItem


def create_lost_item(data, db: Session):

    item = LostItem(
        item_name=data.item_name,
        category=data.category,
        description=data.description,
        lost_date=data.lost_date,
        lost_location=data.lost_location,
        image_url=data.image_url
    )

    db.add(item)
    db.commit()
    db.refresh(item)

    return item


def get_all_lost_items(
    db: Session,
    skip: int = 0,
    limit: int = 10
):
    return (
        db.query(LostItem)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_lost_item(item_id: int, db: Session):
    return db.query(LostItem).filter(
        LostItem.id == item_id
    ).first()
    
def update_lost_item(
    item_id: int,
    data,
    db: Session
):
    item = db.query(LostItem).filter(
        LostItem.id == item_id
    ).first()

    if not item:
        return None

    item.item_name = data.item_name
    item.category = data.category
    item.description = data.description
    item.lost_date = data.lost_date
    item.lost_location = data.lost_location
    item.image_url = data.image_url

    db.commit()
    db.refresh(item)

    return item


def delete_lost_item(
    item_id: int,
    db: Session
):
    item = db.query(LostItem).filter(
        LostItem.id == item_id
    ).first()

    if not item:
        return None

    db.delete(item)
    db.commit()

    return {
        "message": "Lost item deleted successfully"
    }    
    