from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

from datetime import datetime

from app.database import Base


class Claim(Base):
    __tablename__ = "claims"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    lost_item_id = Column(
        Integer,
        ForeignKey("lost_items.id")
    )

    claimant_name = Column(
        String,
        nullable=False
    )

    claimant_email = Column(
        String,
        nullable=False
    )

    proof = Column(
        String,
        nullable=False
    )

    status = Column(
        String,
        default="pending"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )