"""
Schemas for requests 
"""
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

class SessionCreate(BaseModel):
    user_id: str

class SessionOut(BaseModel):
    model_config = {"from_attributes": True}

    id: str
    user_id: str
    status: str
    created_at: datetime
    updated_at: datetime

class MesssageIn(BaseModel):
    role: Literal["user", "assistant", "system", "tool"]
    content: str = Field(min_length=1)
    
class MessageOut(BaseModel):
    model_config = {"from_attributes": True}

    id: int
    session_id: str
    role: Literal["user", "assistant", "system", "tool"]
    content: str = Field(min_length=1)
    created_at: datetime    