from pydantic import BaseModel, EmailStr

class Creator(BaseModel):
    username: str
    email: EmailStr
    hashed_password: str
    is_active: bool = True

class Article(BaseModel):
    title: str
    content: str

class CreatorResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_active: bool

    model_config = {"from_attributes": True}

class ArticleResponse(Article):
    id: int
    creator_id: int

    model_config = {"from_attributes": True}