from sqlalchemy import Column, Integer, Text, String, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class UserProfile(Base):
    __tablename__ = "user_profiles"

    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    bio = Column(Text, nullable=True)
    skills = Column(JSONB, nullable=True, default=list) # Array of skills
    interests = Column(JSONB, nullable=True, default=list)
    phone_number = Column(String(20), nullable=True)
    
    # user = relationship("User", back_populates="profile") # Add back_populates to User if needed
