from pydantic import BaseModel

from datetime import datetime



class ClaimCreate(BaseModel):

    found_item_id: int



class ClaimResponse(BaseModel):

    id: int

    user_id: int

    found_item_id: int

    status: str

    created_at: datetime



    class Config:

        from_attributes = True