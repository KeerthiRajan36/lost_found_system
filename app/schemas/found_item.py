from pydantic import BaseModel

from datetime import date

from typing import Optional



class FoundItemCreate(BaseModel):

    item_name: str

    category: str

    description: Optional[str] = None

    found_date: date

    found_location: str

    image_url: Optional[str] = None




class FoundItemResponse(BaseModel):

    id: int

    item_name: str

    category: str

    description: Optional[str]

    found_date: date

    found_location: str

    image_url: Optional[str]

    status: str



    class Config:

        from_attributes = True