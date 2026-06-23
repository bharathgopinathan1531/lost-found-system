from sqlalchemy.orm import Session

from app.models.lost_item import LostItem
from app.models.found_item import FoundItem
from app.models.claim import Claim


def get_report(db: Session):

    total_lost_items = db.query(LostItem).count()

    total_found_items = db.query(FoundItem).count()

    total_claims = db.query(Claim).count()

    return {
        "total_lost_items": total_lost_items,
        "total_found_items": total_found_items,
        "total_claims": total_claims
    }
    
def get_total_lost_items(db: Session):
    return {
        "total_lost_items":
        db.query(LostItem).count()
    }


def get_total_found_items(db: Session):
    return {
        "total_found_items":
        db.query(FoundItem).count()
    }


def get_successful_claims(db: Session):
    return {
        "successful_claims":
        db.query(Claim)
        .filter(Claim.status == "approved")
        .count()
    }    