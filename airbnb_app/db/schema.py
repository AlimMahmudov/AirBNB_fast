from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from airbnb_app.db.models import RoleChoices, ChoicesPropertyType, RoleChoicesProperty, ChoicesStatus
from datetime import datetime

class UserProfileSchema(BaseModel):
    id: int
    user_name: str
    email: EmailStr
    phone_number: Optional[int]
    role : RoleChoices
    created_date : datetime
    password: str

    class Config:
        form_attributes = True


class UserProfileLoginSchema(BaseModel):
    email: EmailStr
    password: str

    class Config:
        form_attributes = True


class PropertySchema(BaseModel):
    id: int
    title: str
    description: str
    price_per_night: int
    city: str
    address: str
    property_type: ChoicesPropertyType
    rules: RoleChoicesProperty
    max_guests: int
    is_active: bool

    owner_id: int


    class Config:
        form_attributes = True


class PropertyImageSchema(BaseModel):
    id: int
    images: str
    property_id: int


    class Config:
        form_attributes = True


class BookingSchema(BaseModel):
    id: int
    check_in: datetime
    check_out: datetime
    status: ChoicesStatus
    property_id: int
    guest_id: int

    class Config:
        form_attributes = True



class ReviewSchema(BaseModel):
    id: int
    rating: int = Field(None, gt=0, lt=6)
    comment : str
    property_id : int
    guest_id : int
    created_date: datetime

    class Config:
        form_attributes = True