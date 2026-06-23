from fastapi import APIRouter, BackgroundTasks
from fastapi import Depends

from sqlalchemy.orm import Session

from app.dependencies import get_db

from app.schemas.claim import (
    ClaimCreate,
    ClaimResponse
)

from app.services.claim_service import (
    create_claim,
    get_all_claims,
    get_claim,
    approve_claim,
    reject_claim
)

router = APIRouter(
    prefix="/claims",
    tags=["Claims"]
)

@router.post(
    "/{found_item_id}",
    response_model=ClaimResponse
)
def create_new_claim(
    found_item_id: int,
    data: ClaimCreate,
    db: Session = Depends(get_db)
):
    return create_claim(
        found_item_id,
        data,
        db
    )


@router.get(
    "",
    response_model=list[ClaimResponse]
)

def get_claims(
    status: str = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    claims = get_all_claims(
        db,
        skip,
        limit
        )

    if status:
        claims = [
            claim for claim in claims
            if claim.status.lower() == status.lower()
        ]

    return claims

@router.get(
    "/{claim_id}",
    response_model=ClaimResponse
)
def get_single_claim(
    claim_id: int,
    db: Session = Depends(get_db)
):
    return get_claim(claim_id, db)

@router.put(
    "/{claim_id}/approve"
)
def approve(
    claim_id: int,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    return approve_claim(
        claim_id,
        background_tasks,
        db
    )
    
@router.put(
    "/{claim_id}/reject"
)
def reject(
    claim_id: int,
    db: Session = Depends(get_db)
):
    return reject_claim(
        claim_id,
        db
    )    