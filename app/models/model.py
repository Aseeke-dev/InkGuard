from sqlalchemy import Column, Integer, String, ForeignKey, Text, TIMESTAMP, Boolean
from sqlalchemy.orm import relationship
from app.db.base import Base
from sqlalchemy.sql import func

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(Text, nullable=True)
    uploaded_article_path = Column(String, nullable=True)
    creator_id = Column(Integer, ForeignKey("creators.id"), nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())
    creator = relationship("Creator", back_populates="articles")

class Creator(Base):
    __tablename__ = "creators"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    profile_image_path = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    articles = relationship("Article", back_populates="creator")