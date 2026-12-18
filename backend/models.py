from sqlalchemy import Column, Integer, String , DateTime, func
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    github_id = Column(Integer,unique=True, nullable=False)
    username = Column(String,nullable=False)
    avatar_url = Column(String,nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())