from fastapi import APIRouter, Depends, HTTPException, status
from app.models.article import Article as ArticleModel
from app.schema.schema import Article, ArticleResponse
from app.db.db import get_db
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from typing import Annotated

router = APIRouter(prefix='/article')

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