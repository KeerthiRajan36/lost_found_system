from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    Enum
)

from sqlalchemy.orm import relationship

from app.database.database import Base

import enum



class FoundStatus(str, enum.Enum):

    AVAILABLE = "Available"

    CLAIMED = "Claimed"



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
        Date,
        nullable=False
    )


    found_location = Column(
        String,
        nullable=False
    )


    image_url = Column(
        String
    )


    status = Column(
        Enum(FoundStatus),
        default=FoundStatus.AVAILABLE
    )



    claims = relationship(
        "Claim",
        back_populates="found_item",
        cascade="all, delete"
    )