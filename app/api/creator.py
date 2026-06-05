from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.creator import Creator as CreatorModel
from app.schema.schema import Creator, CreatorResponse
from app.db.db import get_db
from app.core.security import get_password_hash

router = APIRouter(prefix='/creator')

@router.post("/", response_model=CreatorResponse)
async def create_user(creator:Creator, db: Session = Depends(get_db)):
    creator.hashed_password = get_password_hash(creator.hashed_password)
    new_creator = CreatorModel(**creator.model_dump())
    db.add(new_creator)
    db.commit()
    db.refresh(new_creator)
    return new_creator