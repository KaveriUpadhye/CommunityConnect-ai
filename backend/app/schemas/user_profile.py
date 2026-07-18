from pydantic import BaseModel
from typing import List, Optional

class UserProfileBase(BaseModel):
    bio: Optional[str] = None
    skills: List[str] = []
    interests: List[str] = []
    phone_number: Optional[str] = None

class UserProfileUpdate(UserProfileBase):
    pass

class UserProfileResponse(UserProfileBase):
    user_id: int

    class Config:
        from_attributes = True
