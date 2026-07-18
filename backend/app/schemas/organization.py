from pydantic import BaseModel, HttpUrl
from typing import Optional, List
from datetime import datetime
from app.models.organization import OrgRole

class OrganizationBase(BaseModel):
    name: str
    description: Optional[str] = None
    website: Optional[str] = None

class OrganizationCreate(OrganizationBase):
    pass

class OrganizationResponse(OrganizationBase):
    id: int
    is_verified: bool
    created_at: datetime

    class Config:
        from_attributes = True

class OrganizationMemberBase(BaseModel):
    org_id: int
    user_id: int
    role: OrgRole

class OrganizationMemberAdd(BaseModel):
    user_id: int
    role: OrgRole = OrgRole.MEMBER

class OrganizationMemberResponse(OrganizationMemberBase):
    id: int
    joined_at: datetime

    class Config:
        from_attributes = True
