from sqlalchemy.orm import Session


from app.models.claim import (
    Claim,
    ClaimStatus
)


from app.models.found_item import (
    FoundStatus
)



def create_claim(
        db,
        user_id,
        found_item_id
):


    claim = Claim(

        user_id=user_id,

        found_item_id=found_item_id

    )


    db.add(claim)

    db.commit()

    db.refresh(claim)


    return claim





def approve_claim(
        db,
        claim
):


    existing = db.query(
        Claim
    ).filter(

        Claim.found_item_id ==
        claim.found_item_id,

        Claim.status ==
        ClaimStatus.APPROVED

    ).first()



    if existing:

        return None



    claim.status = ClaimStatus.APPROVED



    claim.found_item.status = (
        FoundStatus.CLAIMED
    )



    db.commit()

    db.refresh(claim)


    return claim