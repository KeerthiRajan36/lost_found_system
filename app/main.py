from fastapi import FastAPI


from app.database.database import engine

from app.database.database import Base


from app.models import *


from app.routers import (

    auth_router,

    user_router,

    lost_item_router,

    found_item_router,

    claim_router,

    match_router,

    report_router

)



from app.exceptions.handlers import *

from app.exceptions.custom_exception import *



app = FastAPI(

    title="Lost & Found Management System",

    version="1.0.0"

)



Base.metadata.create_all(

    bind=engine

)



# Routers


app.include_router(

    auth_router.router,

    prefix="/api/v1"

)


app.include_router(

    user_router.router,

    prefix="/api/v1"

)


app.include_router(

    lost_item_router.router,

    prefix="/api/v1"

)


app.include_router(

    found_item_router.router,

    prefix="/api/v1"

)


app.include_router(

    claim_router.router,

    prefix="/api/v1"

)


app.include_router(

    match_router.router,

    prefix="/api/v1"

)


app.include_router(

    report_router.router,

    prefix="/api/v1"

)




@app.get("/")
def home():

    return {

        "message":

        "Lost & Found System API Running"

    }