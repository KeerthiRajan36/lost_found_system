from sqlalchemy import (
    Column,
    Integer,
    Enum,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship

from app.database.database import Base

from datetime import datetime

import enum



class ClaimStatus(str, enum.Enum):

    PENDING = "Pending"

    APPROVED = "Approved"

    REJECTED = "Rejected"



class Claim(Base):

    __tablename__ = "claims"



    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    user_id = Column(
        Integer,
        ForeignKey(
            "users.id"
        ),
        nullable=False
    )


    found_item_id = Column(
        Integer,
        ForeignKey(
            "found_items.id"
        ),
        nullable=False
    )


    status = Column(
        Enum(ClaimStatus),
        default=ClaimStatus.PENDING
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )



    user = relationship(
        "User",
        back_populates="claims"
    )


    found_item = relationship(
        "FoundItem",
        back_populates="claims"
    )