from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class BlogBase(BaseModel):
    title: str
    description: Optional[str] = None
    image: Optional[str] = None


class BlogCreate(BlogBase):
    pass


class BlogUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None


class BlogResponse(BlogBase):
    id: int
    created_at: datetime
    updated_at: datetime
    image: Optional[str] = None

    class Config:
        from_attributes = True
