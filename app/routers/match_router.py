from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session


from app.database.database import get_db


from app.services.matching_service import (
    find_matches
)



router = APIRouter(

    prefix="/matches",

    tags=["Matching"]

)



@router.get("")
def matches(

    db:Session=Depends(get_db)

):

    return find_matches(db)