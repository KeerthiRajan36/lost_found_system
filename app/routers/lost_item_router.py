from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.database import get_db


from app.dependencies.auth import (
    get_current_user
)


from app.schemas.lost_item import (
    LostItemCreate,
    LostItemResponse,
    LostItemUpdate
)


from app.services import lost_item_service



router = APIRouter(
    prefix="/lost-items",
    tags=["Lost Items"]
)



@router.post(
    "",
    response_model=LostItemResponse
)
def create(
    data: LostItemCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return lost_item_service.create_lost_item(
        db,
        data,
        user.id
    )





@router.get(
    "",
    response_model=list[LostItemResponse]
)
def get_all(
    category:str=None,
    db:Session=Depends(get_db)
):

    return lost_item_service.get_lost_items(
        db,
        category
    )





@router.get(
    "/{id}",
    response_model=LostItemResponse
)
def get_one(
    id:int,
    db:Session=Depends(get_db)
):

    item = lost_item_service.get_lost_item(
        db,
        id
    )


    if not item:

        raise HTTPException(
            404,
            "Lost item not found"
        )


    return item





@router.put(
    "/{id}",
    response_model=LostItemResponse
)
def update(
    id:int,
    data:LostItemUpdate,
    db:Session=Depends(get_db)
):


    item = lost_item_service.get_lost_item(
        db,
        id
    )


    if not item:

        raise HTTPException(
            404,
            "Item not found"
        )


    return lost_item_service.update_lost_item(
        db,
        item,
        data
    )





@router.delete("/{id}")
def delete(
    id:int,
    db:Session=Depends(get_db)
):

    item = lost_item_service.get_lost_item(
        db,
        id
    )


    if not item:

        raise HTTPException(
            404,
            "Item not found"
        )


    lost_item_service.delete_lost_item(
        db,
        item
    )


    return {
        "message":
        "Deleted successfully"
    }