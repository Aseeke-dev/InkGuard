from fastapi import APIRouter, Depends, HTTPException, status, File, UploadFile, Form
from app.models.model import Article as ArticleModel
from app.schema.schema import Article, ArticleResponse
from app.db.db import get_db
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from typing import Annotated
import uuid
import os
from fastapi.staticfiles import StaticFiles

router = APIRouter(prefix='/article')

UPLOAD_DIR = "upload/article"
os.makedirs(UPLOAD_DIR, exist_ok=True)

router.mount('/upload', StaticFiles(directory='upload'), 'upload')

ALLOWED_EXTENSION = 'application/pdf'

@router.get('/', response_model=list[ArticleResponse])
async def get_articles(db: Session = Depends(get_db)):
    articles = db.query(ArticleModel).all()
    return articles

@router.get('/{article_id}', response_model=ArticleResponse)
async def get_article(article_id: int, db: Session = Depends(get_db)):
    article = db.query(ArticleModel).filter(ArticleModel.id == article_id).first()
    if not article:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Article not found')
    return article

@router.post('/upload')
async def upload_pdf(current_user: Annotated[int, Depends(get_current_user)], title: str = Form(...), file: UploadFile = File(...), db: Session = Depends(get_db)):

    if file.content_type != ALLOWED_EXTENSION:
        raise HTTPException(
            status_code= status.HTTP_400_BAD_REQUEST,
            detail="Invalid file path. Only PDF allowed"
        )
    
    file_extension = file.filename.split('.')[-1]
    unique_filename = f"{uuid.uuid4()}.{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    try:
        content = await file.read()
        with open(file_path, 'wb') as f:
            f.write(content)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    finally:
        await file.close()
    
    uploaded_article_path = f"/upload/article/{unique_filename}"

    try:
#        user_id = 1 if hasattr(1, 'id') else 1

        new_db = ArticleModel(title=title, uploaded_article_path=uploaded_article_path, creator_id=current_user)
        db.add(new_db)
        db.commit()
        db.refresh(new_db)
        return {
        "title": title, 
        "article_path": uploaded_article_path
    }
    except Exception as db_err:
        # This prevents FastAPI from evaluating the file bytes during a validation failure
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Database or Parsing Error: {str(db_err)}"
        )

@router.post('/', response_model=ArticleResponse)
async def create_post(
    post: Article,
    current_user: Annotated[int, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    new_post = ArticleModel(**post.model_dump(), creator_id=current_user)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.put('/{article_id}', response_model=ArticleResponse)
async def update_post(
    article_id: int,
    updated_post: Article,
    current_user: Annotated[int, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    article = db.query(ArticleModel).filter(ArticleModel.id == article_id).first()
    if not article:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Article not found')
    if article.creator_id != current_user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Not authorized to update this article')

    article.title = updated_post.title
    article.content = updated_post.content
    db.commit()
    db.refresh(article)
    return article

@router.delete('/{article_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(
    article_id: int,
    current_user: Annotated[int, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    article = db.query(ArticleModel).filter(ArticleModel.id == article_id).first()
    if not article:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Article not found')
    if article.creator_id != current_user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Not authorized to delete this article')

    db.delete(article)
    db.commit()
    return None