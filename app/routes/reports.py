from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.dependencies import get_db

from app.services.report_service import get_report, get_total_lost_items, get_total_found_items, get_successful_claims

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)

@router.get("")
def reports(
    db: Session = Depends(get_db)
):
    return get_report(db)

@router.get("/total-lost-items")
def total_lost_items(
    db: Session = Depends(get_db)
):
    return get_total_lost_items(db)


@router.get("/total-found-items")
def total_found_items(
    db: Session = Depends(get_db)
):
    return get_total_found_items(db)


@router.get("/successful-claims")
def successful_claims(
    db: Session = Depends(get_db)
):
    return get_successful_claims(db)