from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    Enum,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.database import Base

import enum



class LostStatus(str, enum.Enum):

    OPEN = "Open"

    MATCHED = "Matched"

    CLOSED = "Closed"



class LostItem(Base):

    __tablename__ = "lost_items"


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


    lost_date = Column(
        Date,
        nullable=False
    )


    lost_location = Column(
        String,
        nullable=False
    )


    image_url = Column(
        String
    )


    status = Column(
        Enum(LostStatus),
        default=LostStatus.OPEN
    )


    user_id = Column(
        Integer,
        ForeignKey(
            "users.id"
        ),
        nullable=False
    )



    owner = relationship(
        "User",
        back_populates="lost_items"
    )