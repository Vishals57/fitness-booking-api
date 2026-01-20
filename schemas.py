# Pydantic models (data validation)

from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import List, Optional

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class ClassCreate(BaseModel):
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int

class ClassOut(ClassCreate):
    id: int
    class Config:
        from_attributes = True

class BookingCreate(BaseModel):
    class_id: int
    client_name: str
    client_email: EmailStr