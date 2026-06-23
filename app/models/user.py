from sqlalchemy import Column, Integer, String, Enum
from sqlalchemy.orm import relationship

from app.database.database import Base

import enum



class UserRole(str, enum.Enum):

    ADMIN = "Admin"

    USER = "User"



class User(Base):

    __tablename__ = "users"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    name = Column(
        String,
        nullable=False
    )


    email = Column(
        String,
        unique=True,
        index=True,
        nullable=False
    )


    password = Column(
        String,
        nullable=False
    )


    role = Column(
        Enum(UserRole),
        default=UserRole.USER
    )



    # Relationship

    lost_items = relationship(
        "LostItem",
        back_populates="owner",
        cascade="all, delete"
    )


    claims = relationship(
        "Claim",
        back_populates="user",
        cascade="all, delete"
    )