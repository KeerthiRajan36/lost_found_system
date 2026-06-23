from sqlalchemy.orm import Session


from app.models.lost_item import LostItem



def create_lost_item(
        db: Session,
        data,
        user_id
):


    item = LostItem(

        **data.dict(),

        user_id=user_id

    )


    db.add(item)

    db.commit()

    db.refresh(item)


    return item





def get_lost_items(
        db: Session,
        category=None
):


    query = db.query(LostItem)


    if category:

        query = query.filter(
            LostItem.category == category
        )


    return query.all()





def get_lost_item(
        db: Session,
        item_id
):

    return db.query(
        LostItem
    ).filter(
        LostItem.id == item_id
    ).first()





def update_lost_item(
        db,
        item,
        data
):


    for key,value in data.dict(
        exclude_unset=True
    ).items():

        setattr(
            item,
            key,
            value
        )


    db.commit()

    db.refresh(item)


    return item





def delete_lost_item(
        db,
        item
):

    db.delete(item)

    db.commit()