from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.dependencies import get_db

from app.schemas.found_item import (
    FoundItemCreate,
    FoundItemResponse
)

from app.services.found_item_service import (
    create_found_item,
    get_all_found_items,
    get_found_item
)

router = APIRouter(
    prefix="/found-items",
    tags=["Found Items"]
)


@router.post(
    "",
    response_model=FoundItemResponse
)
def create_item(
    data: FoundItemCreate,
    db: Session = Depends(get_db)
):
    return create_found_item(data, db)


@router.get(
    "",
    response_model=list[FoundItemResponse]
)

def get_items(
    status: str = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    
    items = get_all_found_items(
        db,
        skip,
        limit
        )

    if status:
        items = [
            item for item in items
            if item.status.lower() == status.lower()
        ]

    return items


@router.get(
    "/{item_id}",
    response_model=FoundItemResponse
)
def get_item(
    item_id: int,
    db: Session = Depends(get_db)
):
    return get_found_item(item_id, db)