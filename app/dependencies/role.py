from fastapi import HTTPException



def admin_required(user):

    if user.role != "Admin":

        raise HTTPException(

            status_code=403,

            detail="Admin access required"

        )


    return True