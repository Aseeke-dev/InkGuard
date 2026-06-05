from sqlalchemy import Column, Integer, String, ForeignKey, Text, TIMESTAMP
from sqlalchemy.orm import relationship
from app.db.base import Base
from sqlalchemy.sql import func

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(Text)
    creator_id = Column(Integer, ForeignKey("creators.id"))
    created_at = Column(TIMESTAMP, server_default=func.now())
    creator = relationship("Creator", back_populates="articles")