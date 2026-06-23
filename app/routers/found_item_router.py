from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.database import get_db

from app.schemas.found_item import (
    FoundItemCreate,
    FoundItemResponse
)


from app.services import found_item_service



router = APIRouter(
    prefix="/found-items",
    tags=["Found Items"]
)



@router.post(
    "",
    response_model=FoundItemResponse
)
def create(
    data:FoundItemCreate,
    db:Session=Depends(get_db)
):

    return found_item_service.create_found_item(
        db,
        data
    )





@router.get(
    "",
    response_model=list[FoundItemResponse]
)
def get_all(
    status:str=None,
    db:Session=Depends(get_db)
):

    return found_item_service.get_found_items(
        db,
        status
    )





@router.get(
    "/{id}",
    response_model=FoundItemResponse
)
def get_one(
    id:int,
    db:Session=Depends(get_db)
):

    item = found_item_service.get_found_item(
        db,
        id
    )


    if not item:

        raise HTTPException(
            404,
            "Found item not found"
        )


    return item