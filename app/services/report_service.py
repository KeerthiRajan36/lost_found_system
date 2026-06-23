from app.models.lost_item import LostItem

from app.models.found_item import FoundItem

from app.models.claim import Claim, ClaimStatus



def total_lost(db):

    return db.query(
        LostItem
    ).count()




def total_found(db):

    return db.query(
        FoundItem
    ).count()




def successful_claims(db):

    return db.query(
        Claim
    ).filter(
        Claim.status ==
        ClaimStatus.APPROVED
    ).count()