from pydantic import BaseModel, EmailStr

class Creator(BaseModel):
    username: str
    email: EmailStr
    hashed_password: str
    is_active: bool = True

class Article(BaseModel):
    title: str | None = None
    content: str | None = None

class CreatorResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_active: bool

    profile_image_path: str | None = None

    model_config = {"from_attributes": True}

class ArticleResponse(Article):
    id: int
    creator_id: int | None = None
    uploaded_article_path: str | None = None

    model_config = {"from_attributes": True}