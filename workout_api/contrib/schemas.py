
from typing import Annotated
from pydantic import UUID4, BaseModel, Field
from sqlalchemy import DateTime


class BaseSchema(BaseModel):
    class Config:
        extra = 'forbid'
        from_attributes = True


class OutMixin(BaseModel):
    id: Annotated[UUID4, Field(description='identificador')]
    created_at: Annotated[DateTime, Field(description='Data de criação')]
