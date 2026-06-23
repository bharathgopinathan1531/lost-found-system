from sqlalchemy.orm import Session

from app.models.lost_item import LostItem
from app.models.found_item import FoundItem


def find_matches(db: Session):

    lost_items = db.query(LostItem).all()
    found_items = db.query(FoundItem).all()

    matches = []

    for lost in lost_items:
        for found in found_items:

           if (
            lost.item_name.lower() == found.item_name.lower()
            and lost.category.lower() == found.category.lower()
            and lost.lost_location.lower() == found.found_location.lower()
        ):
    
                matches.append({
                    "lost_item_id": lost.id,
                    "lost_item_name": lost.item_name,
                    "found_item_id": found.id,
                    "found_item_name": found.item_name,
                    "location": lost.lost_location
                })

    return matches