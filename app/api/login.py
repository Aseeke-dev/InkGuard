from fastapi import APIRouter, Depends, HTTPException
from app.db.db import get_db
from fastapi.security import OAuth2PasswordRequestForm
from app.core.security import verify_password, create_access_token
from app.models.creator import Creator as CreatorModel
from sqlalchemy.orm import Session

router = APIRouter(prefix='/login', tags=['login'])

@router.post('/')
async def login(db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()):
    creator = db.query(CreatorModel).filter(CreatorModel.email==form_data.username).first()

    if not creator:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    if not verify_password(form_data.password, creator.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    access_token = create_access_token(data={"sub": creator.id})

    return {"access_token": access_token, "token_type": "bearer"}