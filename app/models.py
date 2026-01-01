from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class TaskSchema(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    status: str = "pending"  # e.g., pending, completed
    due_date: Optional[datetime] = None

class UserRegister(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str