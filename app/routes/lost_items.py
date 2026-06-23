from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.dependencies import get_db

from app.schemas.lost_item import (
    LostItemCreate,
    LostItemResponse
)

from app.services.lost_item_service import (
    create_lost_item,
    get_all_lost_items,
    get_lost_item,
    update_lost_item,
    delete_lost_item
)

router = APIRouter(
    prefix="/lost-items",
    tags=["Lost Items"]
)


@router.post(
    "",
    response_model=LostItemResponse
)
def create_item(
    data: LostItemCreate,
    db: Session = Depends(get_db)
):
    return create_lost_item(data, db)


@router.get(
    "",
    response_model=list[LostItemResponse]
)

def get_items(
    category: str = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    
    items = get_all_lost_items(
        db,
        skip,
        limit
        )

    if category:
        items = [
            item for item in items
            if item.category.lower() == category.lower()
        ]

    return items


@router.get(
    "/{item_id}",
    response_model=LostItemResponse
)
def get_item(
    item_id: int,
    db: Session = Depends(get_db)
):
    return get_lost_item(item_id, db)

@router.put(
    "/{item_id}",
    response_model=LostItemResponse
)
def update_item(
    item_id: int,
    data: LostItemCreate,
    db: Session = Depends(get_db)
):
    return update_lost_item(
        item_id,
        data,
        db
    )
    
@router.delete(
    "/{item_id}"
)
def delete_item(
    item_id: int,
    db: Session = Depends(get_db)
):
    return delete_lost_item(
        item_id,
        db
    )    