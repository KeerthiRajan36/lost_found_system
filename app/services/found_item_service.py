from sqlalchemy.orm import Session

from app.models.found_item import FoundItem



def create_found_item(
        db,
        data
):


    item = FoundItem(
        **data.dict()
    )


    db.add(item)

    db.commit()

    db.refresh(item)


    return item





def get_found_items(
        db,
        status=None
):


    query = db.query(
        FoundItem
    )


    if status:

        query=query.filter(
            FoundItem.status == status
        )


    return query.all()




def get_found_item(
        db,
        item_id
):

    return db.query(
        FoundItem
    ).filter(
        FoundItem.id == item_id
    ).first()