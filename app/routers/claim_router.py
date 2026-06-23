from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.database import get_db

from app.dependencies.auth import get_current_user


from app.schemas.claim import (
    ClaimResponse
)


from app.models.claim import (
    Claim,
    ClaimStatus
)


from app.services import claim_service


from app.utils.email import (
    send_claim_approval_email
)


from fastapi import BackgroundTasks



router = APIRouter(

    prefix="/claims",

    tags=["Claims"]

)



# Create Claim

@router.post(
    "/{found_item_id}",
    response_model=ClaimResponse
)
def create_claim(

    found_item_id:int,

    db:Session=Depends(get_db),

    user=Depends(get_current_user)

):


    claim = claim_service.create_claim(

        db,

        user.id,

        found_item_id

    )


    return claim




# Get Claims

@router.get(
    "",
    response_model=list[ClaimResponse]
)
def get_claims(

    status:str=None,

    db:Session=Depends(get_db)

):


    query = db.query(Claim)


    if status:

        query=query.filter(
            Claim.status == status
        )


    return query.all()





# Approve Claim

@router.put(
    "/{claim_id}/approve",
    response_model=ClaimResponse
)
def approve_claim(

    claim_id:int,

    background_tasks:BackgroundTasks,

    db:Session=Depends(get_db)

):


    claim = db.query(
        Claim
    ).filter(
        Claim.id == claim_id
    ).first()



    if not claim:

        raise HTTPException(

            404,

            "Claim not found"

        )



    result = claim_service.approve_claim(

        db,

        claim

    )


    if not result:

        raise HTTPException(

            400,

            "Another claim already approved"

        )



    # Email notification

    background_tasks.add_task(

        send_claim_approval_email,

        claim.user.email,

        claim.found_item.item_name

    )


    return result






# Reject Claim

@router.put(
    "/{claim_id}/reject",
    response_model=ClaimResponse
)
def reject_claim(

    claim_id:int,

    db:Session=Depends(get_db)

):


    claim=db.query(
        Claim
    ).filter(
        Claim.id==claim_id
    ).first()



    if not claim:

        raise HTTPException(
            404,
            "Claim not found"
        )


    claim.status = ClaimStatus.REJECTED


    db.commit()

    db.refresh(claim)


    return claim