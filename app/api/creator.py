from fastapi import APIRouter, Depends, HTTPException, File,UploadFile, status, Form
from sqlalchemy.orm import Session
from app.models.model import Creator as CreatorModel
from app.schema.schema import Creator, CreatorResponse
from app.db.db import get_db
from app.core.security import get_password_hash
import os
import uuid
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from app.core.security import get_current_user
from typing import Annotated

router = APIRouter(prefix='/creator')

UPLOAD_DIR = "static/profile_picture"
os.makedirs(UPLOAD_DIR, exist_ok=True)

router.mount('/static', StaticFiles(directory='static'), 'static')

ALLOWED_EXTENSIONS = {"image/png", "image/jpeg", "image/jpg"}

@router.post("/", response_model=CreatorResponse)
async def create_user(username: str = Form(...), email: str = Form(...), hashed_password: str = Form(...),is_active: bool = Form(True),file: UploadFile | None = File(None), db: Session = Depends(get_db)):
    profile_image_url = None
    if file:
        if file.content_type not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid file type. Only JPEG and PNG allowedd"
            )
        
        file_extension = file.filename.split('.')[-1]
        unique_filename = f"{uuid.uuid4()}.{file_extension}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)

        try:
            content = await file.read()
            with open(file_path, 'wb') as f:
                f.write(content)
        except Exception:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Fail to save picture"
            )
        finally:
            file.close()

        profile_image_url = f"/static/profile_picture/{unique_filename}"
    hashed_password = get_password_hash(hashed_password)
    new_creator = CreatorModel(username=username, email=email, hashed_password=hashed_password, is_active=is_active, profile_image_path=profile_image_url)
    db.add(new_creator)
    db.commit()
    db.refresh(new_creator)
    return new_creator

@router.get('/{creator_id}', response_model=CreatorResponse)
async def get_creator_profile(creator_id: int, db: Session = Depends(get_db)):
    creator = db.query(CreatorModel).filter(CreatorModel.id == creator_id).first()
    if not creator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Creator not found"
        )
    return creator

@router.patch('/', response_model=CreatorResponse)
async def update_creator_profile(
    current_user: Annotated[int, Depends(get_current_user)],
    username: str | None = Form(None),
    email: str | None = Form(None),
    is_active: bool = Form(True),
    file: UploadFile | None = File(None),
    db: Session = Depends(get_db),
    ):
    creator = db.query(CreatorModel).filter(CreatorModel.id == current_user).first()

    if not creator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Creator not found"
        )
    
    update_data = {}

    if username:
        update_data["username"] = username
    
    if email:
        update_data["email"] = email

    if is_active:
        update_data["is_active"] = is_active

    if file and file.filename:
        if creator.profile_image_path:
            old_filename = creator.profile_image_path.split('/')[-1]
            old_file_path = Path(UPLOAD_DIR)/old_filename
            if not old_file_path.exists():
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="File not found")
            
            try:
                os.remove(old_file_path)
            except Exception as e:
                raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail= str(e))

        if file.content_type not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid file type. Only JPEG and PNG allowedd"
            )
        
        file_extension = file.filename.split('.')[-1]
        unique_filename = f"{uuid.uuid4()}.{file_extension}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)

        try:
            content = await file.read()
            with open(file_path, 'wb') as f:
                f.write(content)
        except Exception:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Fail to save picture"
            )
        finally:
            file.close()

        update_data["profile_image_path"] = f"/static/profile_picture/{unique_filename}"
    
    
    for key, value in update_data.items():
        setattr(creator, key, value)
    db.commit()
    db.refresh(creator)

    return creator