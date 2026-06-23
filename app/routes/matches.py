from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.dependencies import get_db

from app.services.match_service import find_matches

router = APIRouter(
    prefix="/matches",
    tags=["Matches"]
)


@router.get("")
def get_matches(
    db: Session = Depends(get_db)
):
    return find_matches(db)