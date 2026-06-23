from sqlalchemy.orm import Session
from fastapi import BackgroundTasks

from app.models.claim import Claim
from app.models.found_item import FoundItem
from app.models.lost_item import LostItem

from app.services.notification_service import (
    send_claim_approval_email
)


def create_claim(
    found_item_id: int,
    data,
    db: Session
):
    claim = Claim(
        lost_item_id=found_item_id,
        claimant_name=data.claimant_name,
        claimant_email=data.claimant_email,
        proof=data.proof
    )

    db.add(claim)
    db.commit()
    db.refresh(claim)

    return claim


def get_all_claims(
    db: Session,
    skip: int = 0,
    limit: int = 10
):
    return (
        db.query(Claim)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_claim(
    claim_id: int,
    db: Session
):
    return db.query(Claim).filter(
        Claim.id == claim_id
    ).first()


def approve_claim(
    claim_id: int,
    background_tasks: BackgroundTasks,
    db: Session
):
    claim = db.query(Claim).filter(
        Claim.id == claim_id
    ).first()

    if not claim:
        return None

    existing_approved = db.query(Claim).filter(
        Claim.lost_item_id == claim.lost_item_id,
        Claim.status == "approved"
    ).first()

    if existing_approved:
        return {
            "message": "A claim is already approved"
        }

    claim.status = "approved"

    found_item = db.query(FoundItem).filter(
        FoundItem.id == claim.lost_item_id
    ).first()

    if found_item:
        found_item.status = "claimed"

    lost_item = db.query(LostItem).filter(
        LostItem.id == claim.lost_item_id
    ).first()

    if lost_item:
        lost_item.status = "Closed"

    db.commit()

    background_tasks.add_task(
        send_claim_approval_email,
        claim.claimant_email
    )

    return {
        "message": "Claim approved successfully"
    }


def reject_claim(
    claim_id: int,
    db: Session
):
    claim = db.query(Claim).filter(
        Claim.id == claim_id
    ).first()

    if not claim:
        return None

    claim.status = "rejected"

    db.commit()

    return {
        "message": "Claim rejected successfully"
    }