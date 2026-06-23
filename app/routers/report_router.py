from fastapi import APIRouter, Depends


from sqlalchemy.orm import Session


from app.database.database import get_db


from app.services import report_service


from app.schemas.response import (
    CountResponse
)



router = APIRouter(

    prefix="/reports",

    tags=["Reports"]

)




@router.get(
    "/total-lost-items",
    response_model=CountResponse
)
def total_lost(

    db:Session=Depends(get_db)

):

    return {

        "total":
        report_service.total_lost(db)

    }





@router.get(
    "/total-found-items",
    response_model=CountResponse
)
def total_found(

    db:Session=Depends(get_db)

):

    return {

        "total":
        report_service.total_found(db)

    }





@router.get(
    "/successful-claims",
    response_model=CountResponse
)
def successful_claims(

    db:Session=Depends(get_db)

):

    return {

        "total":
        report_service.successful_claims(db)

    }