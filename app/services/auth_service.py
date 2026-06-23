from sqlalchemy.orm import Session

from app.models.user import User

from app.utils.security import (
    hash_password,
    verify_password
)

from app.utils.jwt import (
    create_access_token
)



def register_user(
        db: Session,
        user_data
):


    existing = db.query(User).filter(
        User.email == user_data.email
    ).first()


    if existing:

        return None



    user = User(

        name=user_data.name,

        email=user_data.email,

        password=hash_password(
            user_data.password
        )

    )


    db.add(user)

    db.commit()

    db.refresh(user)


    return user





def login_user(
        db: Session,
        email,
        password
):


    user = db.query(User).filter(
        User.email == email
    ).first()



    if not user:

        return None



    if not verify_password(
        password,
        user.password
    ):

        return None



    token = create_access_token(
        {
            "user_id": user.id
        }
    )


    return token