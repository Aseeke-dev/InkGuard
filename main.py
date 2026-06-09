from fastapi import FastAPI
from app.db.base import Base
from app.api.creator import router as creator_router
from app.db.db import engine
from app.api.article import router as article_router
from app.api.login import router as login_router
from fastapi.middleware.cors import CORSMiddleware
from app.models import model


model.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(creator_router)
app.include_router(article_router)
app.include_router(login_router)
