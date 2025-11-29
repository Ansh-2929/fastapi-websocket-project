from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from datetime import datetime

class RoomCreate(BaseModel):
    name: str
    code: Optional[str] = ""
    language: Optional[str] = "python"
    ai_presence: Optional[bool] = False

class RoomUpdate(BaseModel):
    name: Optional[str]
    code: Optional[str]
    language: Optional[str]
    ai_presence: Optional[bool]

class RoomOut(BaseModel):
    id: UUID
    name: str
    code: str
    language: str
    ai_presence: bool
    created_at: datetime
    updated_at: datetime
