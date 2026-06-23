from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import DateTime

from datetime import datetime

from app.database import Base


class FoundItem(Base):
    __tablename__ = "found_items"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    item_name = Column(
        String,
        nullable=False
    )

    category = Column(
        String,
        nullable=False
    )

    description = Column(
        String
    )

    found_date = Column(
        Date
    )

    found_location = Column(
        String
    )

    image_url = Column(
        String
    )

    status = Column(
        String,
        default="available"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )