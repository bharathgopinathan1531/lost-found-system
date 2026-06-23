from sqlalchemy.orm import Session

from app.models.found_item import FoundItem


def create_found_item(data, db: Session):

    item = FoundItem(
        item_name=data.item_name,
        category=data.category,
        description=data.description,
        found_date=data.found_date,
        found_location=data.found_location,
        image_url=data.image_url
    )

    db.add(item)
    db.commit()
    db.refresh(item)

    return item


def get_all_found_items(
    db: Session,
    skip: int = 0,
    limit: int = 10
):
    return (
        db.query(FoundItem)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_found_item(item_id: int, db: Session):
    return db.query(FoundItem).filter(
        FoundItem.id == item_id
    ).first()