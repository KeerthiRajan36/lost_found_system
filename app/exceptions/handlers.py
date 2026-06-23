from fastapi import Request
from fastapi.responses import JSONResponse


from app.exceptions.custom_exception import (
    ItemNotFoundException,
    UserNotFoundException,
    ClaimAlreadyApprovedException
)



async def item_not_found_handler(
        request: Request,
        exc: ItemNotFoundException
):

    return JSONResponse(

        status_code=404,

        content={
            "message": exc.message
        }

    )



async def user_not_found_handler(
        request: Request,
        exc: UserNotFoundException
):

    return JSONResponse(

        status_code=404,

        content={
            "message": exc.message
        }

    )



async def claim_approved_handler(
        request: Request,
        exc: ClaimAlreadyApprovedException
):

    return JSONResponse(

        status_code=400,

        content={
            "message": exc.message
        }

    )