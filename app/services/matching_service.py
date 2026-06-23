from app.models.lost_item import LostItem
from app.models.found_item import FoundItem



def find_matches(db):


    lost_items = db.query(
        LostItem
    ).all()


    found_items = db.query(
        FoundItem
    ).all()



    matches=[]



    for lost in lost_items:

        for found in found_items:


            score=0


            if lost.item_name.lower() == found.item_name.lower():

                score +=1


            if lost.category == found.category:

                score +=1


            if lost.lost_location.lower() == found.found_location.lower():

                score +=1



            if score >=2:

                matches.append(
                    {
                    "lost_item":lost.id,
                    "found_item":found.id,
                    "score":score
                    }
                )


    return matches